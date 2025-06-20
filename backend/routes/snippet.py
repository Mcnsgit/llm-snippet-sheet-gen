from flask import Blueprint, jsonify, request
from backend.models.snippet import CodeSnippet, CheatSheet
from backend.database import db
from sqlalchemy import or_, and_

snippet_bp = Blueprint('snippet', __name__)

@snippet_bp.route('/snippets', methods=['GET'])
def get_snippets():
    """Get all snippets with optional filtering"""
    language = request.args.get('language')
    library = request.args.get('library')
    use_case = request.args.get('use_case')
    tags = request.args.get('tags')
    
    query = CodeSnippet.query
    
    if language:
        query = query.filter(CodeSnippet.language.ilike(f'%{language}%'))
    if library:
        query = query.filter(CodeSnippet.library.ilike(f'%{library}%'))
    if use_case:
        query = query.filter(CodeSnippet.use_case.ilike(f'%{use_case}%'))
    if tags:
        tag_list = [tag.strip() for tag in tags.split(',')]
        tag_conditions = [CodeSnippet.tags.ilike(f'%{tag}%') for tag in tag_list]
        query = query.filter(or_(*tag_conditions))
    
    snippets = query.order_by(CodeSnippet.created_at.desc()).all()
    return jsonify([snippet.to_dict() for snippet in snippets])

@snippet_bp.route('/snippets', methods=['POST'])
def create_snippet():
    """Create a new code snippet"""
    data = request.json
    
    snippet = CodeSnippet(
        title=data['title'],
        description=data.get('description'),
        code=data['code'],
        language=data['language'],
        library=data.get('library'),
        use_case=data.get('use_case'),
        tags=','.join(data.get('tags', [])) if data.get('tags') else None,
        implementation_notes=data.get('implementation_notes')
    )
    
    db.session.add(snippet)
    db.session.commit()
    return jsonify(snippet.to_dict()), 201

@snippet_bp.route('/snippets/<int:snippet_id>', methods=['GET'])
def get_snippet(snippet_id):
    """Get a specific snippet"""
    snippet = CodeSnippet.query.get_or_404(snippet_id)
    return jsonify(snippet.to_dict())

@snippet_bp.route('/snippets/search', methods=['POST'])
def search_snippets():
    """Advanced search for snippets based on multiple criteria"""
    data = request.json
    language = data.get('language')
    library = data.get('library')
    use_case = data.get('use_case')
    tags = data.get('tags', [])
    
    query = CodeSnippet.query
    
    # Build search conditions
    conditions = []
    
    if language:
        conditions.append(CodeSnippet.language.ilike(f'%{language}%'))
    
    if library:
        conditions.append(or_(
            CodeSnippet.library.ilike(f'%{library}%'),
            CodeSnippet.title.ilike(f'%{library}%'),
            CodeSnippet.description.ilike(f'%{library}%')
        ))
    
    if use_case:
        conditions.append(or_(
            CodeSnippet.use_case.ilike(f'%{use_case}%'),
            CodeSnippet.title.ilike(f'%{use_case}%'),
            CodeSnippet.description.ilike(f'%{use_case}%')
        ))
    
    if tags:
        tag_conditions = []
        for tag in tags:
            tag_conditions.append(CodeSnippet.tags.ilike(f'%{tag}%'))
        if tag_conditions:
            conditions.append(or_(*tag_conditions))
    
    if conditions:
        query = query.filter(and_(*conditions))
    
    snippets = query.order_by(CodeSnippet.created_at.desc()).limit(20).all()
    return jsonify([snippet.to_dict() for snippet in snippets])

@snippet_bp.route('/generate-cheatsheet', methods=['POST'])
def generate_cheatsheet():
    """Generate a cheat sheet based on search criteria"""
    data = request.json
    language = data.get('language')
    library = data.get('library')
    use_case = data.get('use_case')
    tags = data.get('tags', [])
    
    # Search for relevant snippets
    query = CodeSnippet.query
    conditions = []
    
    if language:
        conditions.append(CodeSnippet.language.ilike(f'%{language}%'))
    
    if library:
        conditions.append(or_(
            CodeSnippet.library.ilike(f'%{library}%'),
            CodeSnippet.title.ilike(f'%{library}%'),
            CodeSnippet.description.ilike(f'%{library}%')
        ))
    
    if use_case:
        conditions.append(or_(
            CodeSnippet.use_case.ilike(f'%{use_case}%'),
            CodeSnippet.title.ilike(f'%{use_case}%'),
            CodeSnippet.description.ilike(f'%{use_case}%')
        ))
    
    if tags:
        tag_conditions = []
        for tag in tags:
            tag_conditions.append(CodeSnippet.tags.ilike(f'%{tag}%'))
        if tag_conditions:
            conditions.append(or_(*tag_conditions))
    
    if conditions:
        query = query.filter(and_(*conditions))
    
    snippets = query.order_by(CodeSnippet.created_at.desc()).limit(10).all()
    
    # Generate cheat sheet content
    title_parts = []
    if language:
        title_parts.append(language.title())
    if library:
        title_parts.append(library.title())
    if use_case:
        title_parts.append(use_case.title())
    
    title = f"{' '.join(title_parts)} Cheat Sheet" if title_parts else "Code Snippets Cheat Sheet"
    
    description_parts = []
    if language:
        description_parts.append(f"Language: {language}")
    if library:
        description_parts.append(f"Library: {library}")
    if use_case:
        description_parts.append(f"Use Case: {use_case}")
    
    description = f"Generated for: {', '.join(description_parts)}" if description_parts else "General code snippets"
    
    # Generate markdown content
    content = f"# {title}\\n\\n{description}\\n\\n"
    
    if not snippets:
        content += "No matching code snippets found. Try adjusting your search criteria.\\n"
    else:
        for i, snippet in enumerate(snippets, 1):
            content += f"## {i}. {snippet.title}\\n\\n"
            if snippet.description:
                content += f"{snippet.description}\\n\\n"
            content += f"```{snippet.language}\\n{snippet.code}\\n```\\n\\n"
            if snippet.implementation_notes:
                content += f"**Implementation Notes:** {snippet.implementation_notes}\\n\\n"
            content += "---\\n\\n"
    
    # Save cheat sheet
    cheatsheet = CheatSheet(
        title=title,
        description=description,
        language=language or '',
        library=library or '',
        use_case=use_case or '',
        content=content,
        snippet_ids=','.join([str(s.id) for s in snippets]) if snippets else ''
    )
    
    db.session.add(cheatsheet)
    db.session.commit()
    
    return jsonify({
        'cheatsheet': cheatsheet.to_dict(),
        'snippets': [snippet.to_dict() for snippet in snippets]
    })

@snippet_bp.route('/cheatsheets', methods=['GET'])
def get_cheatsheets():
    """Get all generated cheat sheets"""
    cheatsheets = CheatSheet.query.order_by(CheatSheet.created_at.desc()).all()
    return jsonify([cheatsheet.to_dict() for cheatsheet in cheatsheets])

@snippet_bp.route('/cheatsheets/<int:cheatsheet_id>', methods=['GET'])
def get_cheatsheet(cheatsheet_id):
    """Get a specific cheat sheet"""
    cheatsheet = CheatSheet.query.get_or_404(cheatsheet_id)
    return jsonify(cheatsheet.to_dict())

@snippet_bp.route('/languages', methods=['GET'])
def get_languages():
    """Get all available programming languages"""
    languages = db.session.query(CodeSnippet.language).distinct().all()
    return jsonify([lang[0] for lang in languages if lang[0]])

@snippet_bp.route('/libraries', methods=['GET'])
def get_libraries():
    """Get all available libraries/frameworks"""
    libraries = db.session.query(CodeSnippet.library).distinct().all()
    return jsonify([lib[0] for lib in libraries if lib[0]])

@snippet_bp.route('/use-cases', methods=['GET'])
def get_use_cases():
    """Get all available use cases"""
    use_cases = db.session.query(CodeSnippet.use_case).distinct().all()
    return jsonify([case[0] for case in use_cases if case[0]])

