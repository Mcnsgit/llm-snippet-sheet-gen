import requests
import json
import os
import argparse
import sys
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.create_db import db
from backend.models.documentation import DocumentationSource, DocumentationVersion, DocumentationEntry


LIB_DICT = {
    "Apache HTTP Server": "apache_http_server",
    "Async": "async",
    "Axios": "axios",
    "Babel": "babel~7",
    "Bash": "bash",
    "Bootstrap": "bootstrap~5",
    "CSS": "css",
    "Dart": "dart~2",
    "date-fns": "date_fns",
    "Django": "django~5.2",
    "Django REST Framework": "django_rest_framework",
    "Docker": "docker",
    "Electron": "electron",
    "esbuild": "esbuild",
    "ESLint": "eslint",
    "Express": "express",
    "FastAPI": "fastapi",
    "Git": "git",
    "Homebrew": "homebrew",
    "HTML": "html",
    "HTTP": "http",
    "JavaScript": "javascript",
    "Jest": "jest",
    "Linux man pages": "man",
    "lodash": "lodash~4",
    "Mongoose": "mongoose",
    "Next.js": "nextjs",
    "PHP": "php",
    "PostgreSQL": "postgresql~16",
    "Pygame": "pygame",
    "Python": "python~3.13",
    "React": "react~18",
    "Redis": "redis",
    "Redux": "redux",
    "Sass": "sass",
    "Socket.lO": "socketio~4",
    "Svelte": "svelte~4",
    "Tailwind CSS": "tailwindcss",
    "three.js": "threejs",
    "TypeScript": "typescript~5.1",
    "Vite": "vite~5",
    "Vitest": "vitest",
    "Web APis": "dom",
    "webpack": "webpack~5",
    "WordPress": "wordpress",
}

BASE_URL = "http://localhost:9292/docs"
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'app.db')
DB_URI = f'sqlite:///{DB_PATH}'

def get_db_session():
    """Initializes and returns a new database session."""
    engine = create_engine(DB_URI)
    # The models are defined in their respective modules, but we need to ensure they are loaded
    # for the metadata to be populated correctly.
    DocumentationSource.metadata.create_all(engine)
    DocumentationVersion.metadata.create_all(engine)
    DocumentationEntry.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()

def parse_slug(slug):
    """Parses a slug like 'python~3.13' into a name and version."""
    if '~' in slug:
        name_part, version_part = slug.split('~', 1)
        name = ' '.join(word.capitalize() for word in name_part.replace('_', ' ').split())
        return name, version_part
    
    name = ' '.join(word.capitalize() for word in slug.replace('_', ' ').split())
    return name, 'latest'

def import_docs_to_db(session, friendly_name, slug):
    """
    Downloads documentation for a slug and imports it into the database.
    """
    print(f"Attempting to import documentation for '{friendly_name}' ({slug})...")

    # 1. Fetch the index file
    try:
        index_url = f"{BASE_URL}/{slug}/index.json"
        response = requests.get(index_url)
        response.raise_for_status()
        index_data = response.json()
    except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
        print(f"❌ Error fetching or parsing index for '{slug}': {e}")
        return

    pages = index_data.get('entries', [])
    if not pages:
        print(f"⚠️ No documentation pages found for '{slug}'.")
        return

    # 2. Get or create the documentation source and version
    source_name, version_string = parse_slug(slug)
    
    source = session.query(DocumentationSource).filter_by(name=source_name).first()
    if not source:
        print(f"   -> Creating new source: {source_name}")
        source = DocumentationSource(name=source_name, slug=slug)
        session.add(source)
        session.flush() # Flush to get the source.id

    # Set other versions from this source to is_latest=False
    session.query(DocumentationVersion).filter_by(source_id=source.id).update({'is_latest': False})

    version = session.query(DocumentationVersion).filter_by(source_id=source.id, version_string=version_string).first()
    if not version:
        print(f"   -> Creating new version: {version_string}")
        version = DocumentationVersion(source_id=source.id, version_string=version_string, is_latest=True)
        session.add(version)
        session.flush() # Flush to get version.id
    else:
        # If version exists, update it to be the latest
        version.is_latest = True
        # And delete its old entries
        print(f"   -> Version {version_string} already exists. Deleting old entries...")
        session.query(DocumentationEntry).filter_by(version_id=version.id).delete()

    # 3. Fetch each page and create DocumentationEntry objects
    entries_to_add = []
    for i, page in enumerate(pages):
        path = page.get('path')
        if not path:
            continue
        try:
            doc_url = f"{BASE_URL}/{slug}/{path}.json"
            doc_response = requests.get(doc_url, headers={'Connection': 'close'})
            if doc_response.status_code == 200:
                doc_data = doc_response.json()
                entry = DocumentationEntry(
                    version_id=version.id,
                    path=path,
                    name=doc_data.get('name', 'Untitled'),
                    type=doc_data.get('type', 'General'),
                    content_text=doc_data.get('text', '')
                )
                entries_to_add.append(entry)
                
                if i > 0 and i % 100 == 0:
                    print(f"   -> Processed {i} pages...")

        except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
            print(f"   -> ⚠️ Could not process page '{path}': {e}")
    
    # 4. Bulk insert all entries for efficiency
    if entries_to_add:
        print(f"   -> Adding {len(entries_to_add)} entries to the database...")
        session.bulk_save_objects(entries_to_add)

    session.commit()
    print(f"✅ Finished importing {len(entries_to_add)} pages for '{friendly_name}'.")

def main():
    parser = argparse.ArgumentParser(description="Download documentation from DevDocs and store it in the database.")
    parser.add_argument('names', nargs='+', help="The friendly names of the docs to download (e.g., 'Python', 'React').")
    parser.add_argument('--recreate', action='store_true', help="Drop and recreate documentation tables before importing.")
    args = parser.parse_args()

    session = get_db_session()

    if args.recreate:
        print("🚨 Dropping and recreating documentation tables...")
        DocumentationEntry.__table__.drop(session.get_bind(), checkfirst=True)
        DocumentationVersion.__table__.drop(session.get_bind(), checkfirst=True)
        DocumentationSource.__table__.drop(session.get_bind(), checkfirst=True)
        DocumentationSource.metadata.create_all(session.get_bind())
        DocumentationVersion.metadata.create_all(session.get_bind())
        DocumentationEntry.metadata.create_all(session.get_bind())
        print("   -> Tables recreated.")

    for name in args.names:
        slug = LIB_DICT.get(name)
        if slug:
            import_docs_to_db(session, name, slug)
        else:
            print(f"🤷‍♀️ Could not find a mapping for '{name}'. Please add it to LIB_DICT.")
            
    session.close()

if __name__ == '__main__':
    main() 