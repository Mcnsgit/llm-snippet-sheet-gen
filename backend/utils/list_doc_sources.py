import sys
import os

# We will run this script as a module, so relative imports are needed.
from ..database import SessionLocal
from ..models.documentation import DocumentationSource

def list_sources():
    """
    Connects to the database and prints a list of all names from the
    documentation_source table.
    """
    db = SessionLocal()
    try:
        print("📚 Available documentation sources in the database:")
        sources = db.query(DocumentationSource.name).all()
        if not sources:
            print(" -> No sources found. Please run the ingest script first.")
        
        for (name,) in sources:
            print(f"   - \"{name}\"")
            
    finally:
        db.close()

if __name__ == "__main__":
    list_sources() 