import sys
import os
import argparse
from sqlalchemy.orm import Session
import json
import asyncio
import time

# Use the async client for batch operations
from anthropic import AsyncAnthropic
from dotenv import load_dotenv

from .database import SessionLocal, engine, Base
from .models.documentation import DocumentationEntry, DocumentationVersion, DocumentationSource
from .models.snippet import Snippet

# The single-request generation function is no longer used here, but kept in its module for the interactive endpoint.
# from .routes.generate import call_generative_ai_model

# Load environment variables from .env file
load_dotenv()

# Initialize the async client
client = AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

async def generate_and_store_snippets_batch(db: Session, language: str, limit: int = 10, dry_run: bool = False, model: str = "claude-3-5-sonnet-20240620"):
    """
    Fetches documentation entries, creates a batch job to generate snippets,
    waits for completion, and then stores the results.
    """
    existing_entry_names = db.query(DocumentationEntry.name).join(Snippet, Snippet.title.like(DocumentationEntry.name + '%')).join(DocumentationEntry.version).join(DocumentationVersion.source).filter(DocumentationSource.name == language).all()
    existing_names = {name for (name,) in existing_entry_names}

    query = db.query(DocumentationEntry).join(DocumentationEntry.version).join(DocumentationVersion.source).filter(DocumentationSource.name == language).filter(DocumentationEntry.name.notin_(existing_names))
    
    entries = query.limit(limit).all()

    if not entries:
        print(f"✅ No new documentation entries found to process for '{language}'. It may be complete or not exist.")
        return

    print(f"Found {len(entries)} new documentation entries. Preparing batch request...")

    batch_requests = []
    for entry in entries:
        library_name = entry.version.source.name
        prompt = f"""
        Based on the following documentation for '{entry.name}' in the library '{library_name}', please generate a concise and useful code snippet.

        Documentation Content:
        ---
        {entry.content_text[:2000]} 
        ---

        Your response must be a single, valid JSON object.
        Create a snippet that demonstrates a primary use case.
        The 'tags' should be a JSON array of relevant keywords.
        The 'language' should be '{entry.version.source.name}'.
        The 'library' should be '{library_name}'.
        """
        
        batch_requests.append({
            "custom_id": f"entry_{entry.id}",
            "params": {
                "model": model,
                "system": "You are a helpful assistant designed to generate structured code snippets. Your response MUST be a single, valid JSON object with the following keys: 'title', 'description', 'code', 'language', 'library', 'use_case', 'tags', 'implementation_notes'.",
                "max_tokens": 2048,
                "messages": [{"role": "user", "content": prompt}]
            }
        })
    
    if dry_run:
        print(f"  -> [Dry Run] Would create a batch job for {len(batch_requests)} entries.")
        return

    print(f"📦 Creating batch job for {len(batch_requests)} snippets...")
    try:
        batch_job = await client.beta.messages.batches.create(requests=batch_requests)
        print(f"   -> Batch job created successfully! Job ID: {batch_job.id}")
    except Exception as e:
        print(f"❌ Failed to create batch job: {e}")
        return

    print("   -> Waiting for batch to complete. Polling status every 20 seconds...")
    while batch_job.processing_status not in ["completed", "ended", "failed", "expired"]:
        time.sleep(20)
        batch_job = await client.beta.messages.batches.retrieve(batch_job.id)
        print(f"   -> Batch status: {batch_job.processing_status}...")

    if batch_job.processing_status in ["failed", "expired"]:
        print(f"❌ Batch job finished with status: {batch_job.processing_status}. Aborting.")
        return

    print("✅ Batch job completed. Retrieving and processing results...")
    
    successful_snippets = 0
    result_stream = await client.beta.messages.batches.results(batch_job.id)
    async for entry in result_stream:
        custom_id = entry.custom_id
        if entry.result.type == "succeeded":
            try:
                raw_text = entry.result.message.content[0].text
                # Sometimes the model wraps the JSON in markdown, let's strip it.
                if raw_text.strip().startswith("```json"):
                    raw_text = raw_text.strip()[7:-3].strip()

                generated_data = json.loads(raw_text)

            except (json.JSONDecodeError, IndexError) as e:
                print(f"  -> ⚠️ Failed to parse JSON for {custom_id}: {e}")
                print(f"     Raw content: {entry.result.message.content[0].text[:200]}...")
                continue # Skip to the next result
            
            code_content = generated_data.get('code')
            if isinstance(code_content, list):
                code_content = "\\n".join(str(line) for line in code_content)
            elif isinstance(code_content, dict):
                code_content = json.dumps(code_content, indent=2)
            elif not isinstance(code_content, str):
                code_content = str(code_content) if code_content is not None else ""

            new_snippet = Snippet(
                title=generated_data.get('title'),
                description=generated_data.get('description'),
                code=code_content,
                language=generated_data.get('language'),
                library=generated_data.get('library'),
                tags=json.dumps(generated_data.get('tags', [])),
                use_case=generated_data.get('use_case'),
                implementation_notes=generated_data.get('implementation_notes')
            )
            db.add(new_snippet)
            successful_snippets += 1
            print(f"  -> ✅ Success for {custom_id}: '{new_snippet.title}'")
        elif entry.result.type == "errored":
            print(f"  -> ❌ Error for {custom_id}: {entry.result.error}")
        elif entry.result.type == "expired":
             print(f"  -> ⌛️ Request expired for {custom_id}")
    
    try:
        db.commit()
        print(f"\n✨ Process complete. Successfully stored {successful_snippets} new snippets.")
    except Exception as e:
        print(f"❌ Error committing snippets to database: {e}")
        db.rollback()


def main():
    Base.metadata.create_all(bind=engine)
    
    parser = argparse.ArgumentParser(description="Generate code snippets from documentation using the Anthropic Batch API.")
    parser.add_argument('--language', type=str, required=True, help="The name of the documentation source to process (e.g., 'FastAPI', 'Haskell').")
    parser.add_argument('--limit', type=int, default=10, help="Maximum number of new documentation entries to process.")
    parser.add_argument('--dry-run', action='store_true', help="If set, the script will only print what it would do without creating a batch job.")
    parser.add_argument('--model', type=str, default="claude-3-5-sonnet-20240620", help="The AI model to use for generation.")

    args = parser.parse_args()

    db: Session = SessionLocal()
    try:
        asyncio.run(generate_and_store_snippets_batch(db, language=args.language, limit=args.limit, dry_run=args.dry_run, model=args.model))
    finally:
        db.close()

if __name__ == "__main__":
    main() 