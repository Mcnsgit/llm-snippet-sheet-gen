from backend.database import db
from datetime import datetime

class DocumentationSource(db.Model):
    """Represents a technology or library, e.g., 'Python', 'React'."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    versions = db.relationship('DocumentationVersion', backref='source', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<DocumentationSource {self.name}>'

class DocumentationVersion(db.Model):
    """Represents a specific version of a technology's documentation, e.g., '3.13'."""
    id = db.Column(db.Integer, primary_key=True)
    source_id = db.Column(db.Integer, db.ForeignKey('documentation_source.id'), nullable=False)
    version_string = db.Column(db.String(50), nullable=False)
    is_latest = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    entries = db.relationship('DocumentationEntry', backref='version', lazy=True, cascade="all, delete-orphan")

    __table_args__ = (db.UniqueConstraint('source_id', 'version_string', name='_source_version_uc'),)

    def __repr__(self):
        return f'<DocumentationVersion {self.source.name} {self.version_string}>'

class DocumentationEntry(db.Model):
    """Represents a single page or entry within a documentation version."""
    id = db.Column(db.Integer, primary_key=True)
    version_id = db.Column(db.Integer, db.ForeignKey('documentation_version.id'), nullable=False)
    path = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    type = db.Column(db.String(100))
    content_text = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f'<DocumentationEntry {self.path}>' 