import os
import time
import json
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Blueprint, request, jsonify
from sqlalchemy import or_
from backend.models.documentation import DocumentationSource, DocumentationVersion, DocumentationEntry
from backend.database import db

generate_bp = Blueprint('generate_bp', __name__)

def search_docs_in_db(query: str, language_name: str = 'Python', max_results: int = 5) -> list:
    """
    Performs a search over the documentation stored in the database.
    It searches the latest version of the specified language.
    """
    print(f"🔍 Searching DB docs for '{query}' in the latest version of '{language_name}'...")
    
    session = db.session
    
    # Find the latest version of the requested language
    latest_version = session.query(DocumentationVersion).\
        join(DocumentationSource).\
        filter(DocumentationSource.name == language_name, DocumentationVersion.is_latest == True).\
        first()

    if not latest_version:
        print(f"⚠️ No documentation found for language '{language_name}'.")
        return []

    print(f"   -> Found latest version: {latest_version.version_string}")

    query_terms = [f"%{term}%" for term in query.lower().split()]
    
    # Search for entries within that version matching the query terms.
    # This search looks for matches in the entry's name or content.
    search_filters = [
        or_(
            DocumentationEntry.name.ilike(term),
            DocumentationEntry.content_text.ilike(term)
        ) for term in query_terms
    ]

    results = session.query(DocumentationEntry).\
        filter(DocumentationEntry.version_id == latest_version.id).\
        filter(*search_filters).\
        limit(max_results).all()
        
    print(f"   -> Found {len(results)} relevant document sections.")
    
    return [res.content_text for res in results]


def call_generative_ai_model(prompt: str) -> dict:
    """
    Simulates a call to a generative AI model.
    A real implementation would use os.environ.get("AI_API_KEY").
    """
    print(f"🤖 Calling AI model with augmented prompt...")
    # For debugging, let's print the start of the prompt
    print(f"   -> Prompt start: {prompt[:300]}...")
    
    time.sleep(1) # Simulate network latency

    simulated_response = {
        'title': f'Generated Snippet',
        'description': 'This snippet was generated with the help of local documentation.',
        'code': '# This is where the AI would generate code based on the provided documentation context.\n\n# Example:\ndef function_from_docs():\n    pass',
        'language': 'Python',
        'library': 'From Docs',
        'use_case': 'demonstration',
        'tags': 'generated,rag,docs',
        'implementation_notes': 'This response is simulated. The quality of a real response would depend on the provided documentation context.'
    }
    
    print("✅ Simulated AI response generated.")
    return simulated_response


@generate_bp.route('/generate', methods=['POST'])
def generate_snippet():
    """
    Receives a user query, searches local docs, augments the prompt,
    and returns the generated snippet.
    """
    data = request.get_json()
    if not data or 'query' not in data:
        return jsonify({'error': 'Query not provided'}), 400

    user_query = data['query']
    
    # For now, we'll hardcode the language. A real app would let the user choose.
    language_name = "Python" 
    
    # 1. Retrieve relevant documentation (the "R" in RAG)
    try:
        doc_context_list = search_docs_in_db(user_query, language_name)
        doc_context = "\n\n".join(doc_context_list)
    except Exception as e:
        print(f"❌ Error searching docs: {e}")
        doc_context = "" # Proceed without context on error

    # 2. Augment the prompt with the retrieved context (the "A" in RAG)
    augmented_prompt = f"""
Based on the following documentation, please generate a code snippet that answers the user's request.
If the documentation is not relevant, use your general knowledge.

--- DOCUMENTATION CONTEXT ---
{doc_context}
--- END OF CONTEXT ---

USER'S REQUEST: "{user_query}"
"""
    
    # 3. Generate the response (the "G" in RAG)
    try:
        generated_data = call_generative_ai_model(augmented_prompt)
        return jsonify(generated_data)
    except Exception as e:
        print(f"❌ Error calling AI model: {e}")
        return jsonify({'error': 'Failed to generate snippet due to an internal error.'}), 500 