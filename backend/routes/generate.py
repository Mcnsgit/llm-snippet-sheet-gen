import anthropic
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_
import os
import json
import time
import random
from dotenv import load_dotenv
from anthropic import APIStatusError

from .. import database
from ..models.documentation import DocumentationSource, DocumentationVersion, DocumentationEntry
from ..schemas.generate import GenerationRequest, GeneratedSnippet

# Load environment variables from .env file
load_dotenv()

# Initialize the Anthropic client with the version header and a timeout
ANTHROPIC_CLIENT = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    default_headers={"anthropic-version": "2023-06-01"},
    timeout=60.0,  # Add a 60-second timeout to all API requests
)

router = APIRouter(
    prefix="/api",
    tags=["generation"]
)



def search_docs_in_db(db: Session, query: str, language_name: str = 'Python', max_results: int = 5) -> list:
    """
    Performs a search over the documentation stored in the database.
    It searches the latest version of the specified language.
    """
    print(f"🔍 Searching DB docs for '{query}' in the latest version of '{language_name}'...")
    
    latest_version = db.query(DocumentationVersion).\
        join(DocumentationSource).\
        filter(DocumentationSource.name == language_name, DocumentationVersion.is_latest == True).\
        first()

    if not latest_version:
        print(f"⚠️ No documentation found for language '{language_name}'.")
        return []

    print(f"   -> Found latest version: {latest_version.version_string}")

    query_terms = [f"%{term}%" for term in query.lower().split()]
    
    # Search for entries within that version matching the query terms.
    # This search looks for matches in the entry's name or content.
    search_filters = [
        or_(
            DocumentationEntry.name.ilike(term),
            DocumentationEntry.content_text.ilike(term)
        ) for term in query_terms
    ]

    results = db.query(DocumentationEntry).\
        filter(DocumentationEntry.version_id == latest_version.id).\
        filter(*search_filters).\
        limit(max_results).all()
        
    print(f"   -> Found {len(results)} relevant document sections.")
    
    return [res.content_text for res in results]


def call_generative_ai_model(prompt: str, model: str) -> dict:
    """
    Calls the Anthropic API to generate a structured code snippet,
    with retries and exponential backoff for overloaded errors.
    """
    max_retries = 5
    base_delay = 5  # seconds

    for attempt in range(max_retries):
        try:
            system_prompt = "You are a helpful assistant designed to generate structured code snippets. Your response MUST be a single, valid JSON object with the following keys: 'title', 'description', 'code', 'language', 'library', 'use_case', 'tags', 'implementation_notes'."
            response = ANTHROPIC_CLIENT.messages.create(
                model=model,
                system=system_prompt,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Handle potential API responses that are not valid JSON
            try:
                content = json.loads(response.content[0].text)
            except (json.JSONDecodeError, IndexError) as e:
                print(f"❌ Failed to parse JSON from model response: {e}")
                print(f"   -> Raw response: {response.content}")
                # Returning an empty dict to avoid crashing the whole process
                return {}

            # Handle cases where the model returns a list or something other than a dict
            if not isinstance(content, dict):
                print(f"⚠️ Model returned a {type(content)} instead of a dict.")
                print(f"   -> Raw content: {content}")
                return {}

            return content
        
        except APIStatusError as e:
            if e.status_code == 529 and attempt < max_retries - 1:
                delay = (base_delay * (2 ** attempt)) + random.uniform(0, 1)
                print(f"    - API is overloaded. Retrying in {delay:.2f} seconds... (Attempt {attempt + 1}/{max_retries})")
                time.sleep(delay)
                continue
            print(f"❌ API call to model '{model}' failed with status {e.status_code}: {e}")
            raise
        except Exception as e:
            print(f"❌ An unexpected error occurred during API call to model '{model}': {e}")
            raise
    
    raise Exception(f"API call to model '{model}' failed after {max_retries} retries.")


@router.post("/generate", response_model=GeneratedSnippet)
def generate_snippet(request: GenerationRequest, db: Session = Depends(database.get_db)):
    """
    Receives a user query, searches local docs, augments the prompt,
    and returns the generated snippet.
    """
    doc_context_list = search_docs_in_db(db, request.query, request.language)
    doc_context = "\n\n".join(doc_context_list)
    
    augmented_prompt = f"""Context: {doc_context}\n\nQuery: {request.query}"""
    
    try:
        # The interactive endpoint defaults to the latest, most powerful model.
        generated_data = call_generative_ai_model(augmented_prompt, model="claude-3-5-sonnet-20240620")
        return generated_data
    except Exception as e:
        print(f"❌ Error calling AI model: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate snippet.") 