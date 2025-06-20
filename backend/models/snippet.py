from backend.database import db
from datetime import datetime

class CodeSnippet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    code = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(50), nullable=False)
    library = db.Column(db.String(50), nullable=True)
    use_case = db.Column(db.String(100), nullable=True)
    tags = db.Column(db.String(200), nullable=True)
    implementation_notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'code': self.code,
            'language': self.language,
            'library': self.library,
            'use_case': self.use_case,
            'tags': self.tags.split(',') if self.tags else [],
            'implementation_notes': self.implementation_notes,
            'created_at': self.created_at.isoformat()
        }

class CheatSheet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    language = db.Column(db.String(50), nullable=False)
    library = db.Column(db.String(50), nullable=True)
    use_case = db.Column(db.String(100), nullable=True)
    content = db.Column(db.Text, nullable=False)
    snippet_ids = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'language': self.language,
            'library': self.library,
            'use_case': self.use_case,
            'content': self.content,
            'snippet_ids': self.snippet_ids.split(',') if self.snippet_ids else [],
            'created_at': self.created_at.isoformat()
        } 