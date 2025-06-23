import argparse
import os
import json
import sys
from sqlalchemy.orm import Session

# This allows the script to find the 'backend' module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.database import SessionLocal, engine, Base
from backend.models.documentation import DocumentationSource, DocumentationVersion, DocumentationEntry

def ingest_docs(db: Session, source_name: str = None):
    """
    Parses documentation from the 'downloaded_docs' directory and stores it in the database.
    If source_name is provided, it only ingests that specific documentation.
    """
    print("🚀 Starting documentation ingestion...")
    docs_path = 'backend/downloaded_docs'
    all_doc_dirs = [d for d in os.listdir(docs_path) if os.path.isdir(os.path.join(docs_path, d))]

    # If a specific source is requested, filter the directories to process
    dirs_to_process = all_doc_dirs
    if source_name:
        # Find the matching directory, ignoring case and version suffixes (e.g., '~5.2')
        match = next((d for d in all_doc_dirs if d.split('~')[0].lower() == source_name.lower()), None)
        if match:
            dirs_to_process = [match]
            print(f"🎯 Targeting specific documentation source: {match}")
        else:
            print(f"⚠️  Could not find a directory for source '{source_name}'. Aborting.")
            return

    for doc_dir in dirs_to_process:
        # --- 1. Process the Documentation Source (e.g., 'python') ---
        # Handle directories with and without version numbers in their name
        if '~' in doc_dir:
            source_slug, version_string = doc_dir.split('~', 1)
        else:
            source_slug = doc_dir
            version_string = "latest" # Default version if not specified
        
        source_name_display = source_slug.replace('_', ' ').title()

        # Check if source already exists
        source = db.query(DocumentationSource).filter_by(slug=source_slug).first()
        if not source:
            print(f"  -> Creating new source: {source_name_display}")
            source = DocumentationSource(name=source_name_display, slug=source_slug)
            db.add(source)
            db.commit()
        
        # --- 2. Process the Documentation Version ---
        # Check if this specific version already exists
        version = db.query(DocumentationVersion).filter_by(source_id=source.id, version_string=version_string).first()
        if not version:
            # If this is the first version for this source, mark it as latest
            is_first_version = not source.versions
            version = DocumentationVersion(source_id=source.id, version_string=version_string, is_latest=is_first_version)
            db.add(version)
            # Ensure only one version is marked as latest
            if is_first_version:
                for v in source.versions:
                    if v != version:
                        v.is_latest = False
            db.commit()
            print(f"    -> Created new version: {version_string}")
        
        # --- 3. Process the Documentation Entries ---
        index_path = os.path.join(os.path.join(docs_path, doc_dir), 'index.json')
        if not os.path.exists(index_path):
            print(f"    ⚠️ WARNING: index.json not found in {doc_dir}, skipping.")
            continue

        with open(index_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        entries_to_add = []
        for entry in data.get('entries', []):
            entry_path = entry.get('path')
            if not entry_path:
                continue

            # Check if entry already exists to ensure idempotency
            exists = db.query(DocumentationEntry.id).filter_by(
                version_id=version.id, 
                path=entry_path
            ).first()
            
            if not exists:
                entries_to_add.append(DocumentationEntry(
                    version_id=version.id,
                    path=entry_path,
                    name=entry.get('name', ''),
                    type=entry.get('type', ''),
                    content_text=entry.get('text', '') # Assuming the key is 'text'
                ))

        if entries_to_add:
            print(f"      -> Ingesting {len(entries_to_add)} new document entries for {source_name_display} v{version_string}.")
            db.bulk_save_objects(entries_to_add)
            db.commit()
        else:
            print(f"      -> All document entries for {source_name_display} v{version_string} are already up to date.")

def main():
    Base.metadata.create_all(bind=engine)
    parser = argparse.ArgumentParser(description="Ingest documentation into the database.")
    parser.add_argument('--source', type=str, help="Optional: The name of a single documentation source to ingest (e.g., 'FastAPI').")
    args = parser.parse_args()

    db: Session = SessionLocal()
    try:
        ingest_docs(db, source_name=args.source)
    finally:
        db.close()

if __name__ == "__main__":
    main() 