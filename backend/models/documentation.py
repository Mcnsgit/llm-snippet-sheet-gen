from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class DocumentationSource(Base):
    __tablename__ = 'documentation_source'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    versions = relationship('DocumentationVersion', back_populates='source', cascade="all, delete-orphan")

    def __repr__(self):
        return f'<DocumentationSource {self.name}>'

class DocumentationVersion(Base):
    __tablename__ = 'documentation_version'
    id = Column(Integer, primary_key=True)
    source_id = Column(Integer, ForeignKey('documentation_source.id'), nullable=False)
    version_string = Column(String(50), nullable=False)
    is_latest = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    source = relationship('DocumentationSource', back_populates='versions')
    entries = relationship('DocumentationEntry', back_populates='version', cascade="all, delete-orphan")
    
    __table_args__ = (UniqueConstraint('source_id', 'version_string', name='_source_version_uc'),)

    def __repr__(self):
        return f'<DocumentationVersion {self.source.name} {self.version_string}>'

class DocumentationEntry(Base):
    __tablename__ = 'documentation_entry'
    id = Column(Integer, primary_key=True)
    version_id = Column(Integer, ForeignKey('documentation_version.id'), nullable=False)
    path = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    type = Column(String(100))
    content_text = Column(Text, nullable=False)

    version = relationship('DocumentationVersion', back_populates='entries')

    def __repr__(self):
        return f'<DocumentationEntry {self.path}>' 