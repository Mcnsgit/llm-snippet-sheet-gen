import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.main import app
from flask_sqlalchemy import SQLAlchemy

from backend.models.documentation import DocumentationSource, DocumentationVersion, DocumentationEntry
from backend.models.snippet import CodeSnippet
from backend.models.user import User

# Initialize SQLAlchemy
db = SQLAlchemy() 


with app.app_context():
    print("Creating database tables...")
    db.create_all()
    print("✅ Database tables created successfully.") 
    
