import argparse
from sqlalchemy.orm import Session
import json

from ..database import SessionLocal
from ..models.snippet import Snippet

def review_snippets(db: Session, language: str = None, library: str = None, limit: int = 5):
    """
    Fetches and displays snippets from the database for review.
    """
    query = db.query(Snippet)

    if language:
        query = query.filter(Snippet.language == language)
    if library:
        query = query.filter(Snippet.library == library)
    
    snippets = query.limit(limit).all()

    if not snippets:
        print("No snippets found matching the criteria.")
        return

    print(f"Displaying {len(snippets)} snippets for review:\n")

    for i, snippet in enumerate(snippets, 1):
        print(f"--- Snippet #{i} ---")
        print(f"Title: {snippet.title}")
        print(f"Description: {snippet.description}")
        print(f"Language: {snippet.language}")
        print(f"Library: {snippet.library}")
        print(f"Use Case: {snippet.use_case}")
        
        tags = json.loads(snippet.tags) if isinstance(snippet.tags, str) else snippet.tags
        print(f"Tags: {', '.join(tags)}")
        
        print("\n--- Code ---\n")
        print(snippet.code)
        print("\n----------------\n")

def main():
    parser = argparse.ArgumentParser(description="Review generated code snippets from the database.")
    parser.add_argument('--language', type=str, help="Filter snippets by language.")
    parser.add_argument('--library', type=str, help="Filter snippets by library (e.g., 'FastAPI').")
    parser.add_argument('--limit', type=int, default=5, help="Number of snippets to display.")
    
    args = parser.parse_args()

    db: Session = SessionLocal()
    try:
        review_snippets(db, language=args.language, library=args.library, limit=args.limit)
    finally:
        db.close()

if __name__ == "__main__":
    # This script needs to be run as a module from the project root.
    # Example: python3 -m backend.utils.review_snippets --library FastAPI
    main() 