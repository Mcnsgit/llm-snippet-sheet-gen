from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from .. import database
from ..models import snippet as snippet_model

router = APIRouter()

@router.get("/api/search")
def search_snippets(
    language: Optional[str] = Query(None, alias="language"),
    library: Optional[str] = Query(None, alias="library"),
    use_case: Optional[str] = Query(None, alias="use_case"),
    tags: Optional[List[str]] = Query(None, alias="tags"),
    db: Session = Depends(database.get_db)
):
    """
    Searches for code snippets based on a combination of filters.
    """
    query = db.query(snippet_model.Snippet)

    if language:
        query = query.filter(snippet_model.Snippet.language == language)
    
    if library:
        query = query.filter(snippet_model.Snippet.library == library)

    if use_case:
        query = query.filter(snippet_model.Snippet.use_case == use_case)

    if tags:
        # This assumes tags are stored in a way that can be queried.
        # For a simple string field, you might use .contains() for each tag.
        # For a more robust solution, you'd have a many-to-many relationship.
        for tag in tags:
            query = query.filter(snippet_model.Snippet.tags.contains(tag))

    results = query.all()

    if not results:
        # It's better to return an empty list than a 404
        # unless the request itself is invalid.
        return []

    return results 