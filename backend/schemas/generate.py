from pydantic import BaseModel
from typing import Optional

class GenerationRequest(BaseModel):
    query: str
    language: str = "Python"

class GeneratedSnippet(BaseModel):
    title: str
    description: Optional[str] = None
    code: str
    language: str
    library: Optional[str] = None
    use_case: Optional[str] = None
    tags: Optional[str] = None
    implementation_notes: Optional[str] = None 