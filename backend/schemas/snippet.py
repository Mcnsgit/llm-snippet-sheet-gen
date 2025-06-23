from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SnippetBase(BaseModel):
    title: str
    description: Optional[str] = None
    code: str
    language: str
    library: Optional[str] = None
    use_case: Optional[str] = None
    tags: Optional[str] = None
    implementation_notes: Optional[str] = None

class SnippetCreate(SnippetBase):
    pass

class Snippet(SnippetBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True 