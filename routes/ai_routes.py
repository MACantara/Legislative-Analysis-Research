from flask import Blueprint, request, jsonify
from auth_utils import login_required, role_required
from services.ai_service import ai_service

ai_bp = Blueprint('ai', __name__, url_prefix='/api/ai')

@ai_bp.route('/summarize-research', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER', 'COUNCILOR')
def summarize_research():
    """Generate AI summary for research content"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Check if AI service is available
        if not ai_service.is_available():
            return jsonify({'error': 'AI service is not configured. Please set GOOGLE_API_KEY.'}), 503
        
        result = ai_service.summarize_research(data)
        
        if 'error' in result:
            return jsonify(result), 500
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@ai_bp.route('/suggest-legal-basis', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER', 'COUNCILOR')
def suggest_legal_basis():
    """Suggest legal bases for a research topic"""
    try:
        data = request.get_json()
        
        topic = data.get('topic', '').strip()
        problem_statement = data.get('problem_statement', '').strip()
        
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        # Check if AI service is available
        if not ai_service.is_available():
            return jsonify({'error': 'AI service is not configured. Please set GOOGLE_API_KEY.'}), 503
        
        result = ai_service.suggest_legal_basis(topic, problem_statement)
        
        if 'error' in result:
            return jsonify(result), 500
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@ai_bp.route('/draft-problem-statement', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER')
def draft_problem_statement():
    """Help draft a problem statement"""
    try:
        data = request.get_json()
        
        topic = data.get('topic', '').strip()
        context = data.get('context', '').strip()
        
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        # Check if AI service is available
        if not ai_service.is_available():
            return jsonify({'error': 'AI service is not configured. Please set GOOGLE_API_KEY.'}), 503
        
        result = ai_service.draft_problem_statement(topic, context)
        
        if 'error' in result:
            return jsonify(result), 500
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
