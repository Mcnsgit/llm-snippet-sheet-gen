from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import database
from ..models import snippet as snippet_model
from ..schemas import snippet as snippet_schema

router = APIRouter(
    prefix="/api/snippets",
    tags=["snippets"]
)

@router.post("/", response_model=snippet_schema.Snippet)
def create_snippet(snippet: snippet_schema.SnippetCreate, db: Session = Depends(database.get_db)):
    db_snippet = snippet_model.Snippet(**snippet.dict())
    db.add(db_snippet)
    db.commit()
    db.refresh(db_snippet)
    return db_snippet

@router.get("/{snippet_id}", response_model=snippet_schema.Snippet)
def read_snippet(snippet_id: int, db: Session = Depends(database.get_db)):
    db_snippet = db.query(snippet_model.Snippet).filter(snippet_model.Snippet.id == snippet_id).first()
    if db_snippet is None:
        raise HTTPException(status_code=404, detail="Snippet not found")
    return db_snippet

@router.get("/", response_model=List[snippet_schema.Snippet])
def read_snippets(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    snippets = db.query(snippet_model.Snippet).offset(skip).limit(limit).all()
    return snippets

