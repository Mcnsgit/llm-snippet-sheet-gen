from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from ..database import Base

class Snippet(Base):
    __tablename__ = 'snippets'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    code = Column(Text, nullable=False)
    language = Column(String(50), nullable=False)
    library = Column(String(50), nullable=True)
    use_case = Column(String(100), nullable=True)
    tags = Column(String(200), nullable=True)
    implementation_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class CheatSheet(Base):
    __tablename__ = 'cheatsheets'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    language = Column(String(50), nullable=False)
    library = Column(String(50), nullable=True)
    use_case = Column(String(100), nullable=True)
    content = Column(Text, nullable=False)
    snippet_ids = Column(String(200), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())