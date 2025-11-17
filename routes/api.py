from flask import Blueprint, request, jsonify
from flask_login import current_user
from sqlalchemy import or_, extract
from models import db, ResearchEntry, ResearchTag, ResearchEntryTag, LinkedLegislativeItem, User
from auth_utils import login_required, role_required
from datetime import datetime

api_bp = Blueprint('api', __name__, url_prefix='/api')

# ============================================
# RESEARCH ENTRY CRUD
# ============================================

@api_bp.route('/research-entries', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER')
def create_research_entry():
    """Create a new research entry"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('title'):
            return jsonify({'error': 'Title is required'}), 400
        
        # Create research entry
        entry = ResearchEntry(
            title=data.get('title'),
            summary=data.get('summary'),
            problem_statement=data.get('problem_statement'),
            objectives=data.get('objectives'),
            legal_basis=data.get('legal_basis'),
            data_sources=data.get('data_sources'),
            impact_assessment=data.get('impact_assessment'),
            risk_level=data.get('risk_level', 'LOW').upper(),
            created_by_user_id=current_user.id
        )
        
        db.session.add(entry)
        db.session.flush()  # Get the entry ID
        
        # Add tags
        if data.get('tags'):
            for tag_name in data['tags']:
                # Find or create tag
                tag = ResearchTag.query.filter_by(name=tag_name.lower()).first()
                if not tag:
                    tag = ResearchTag(name=tag_name.lower())
                    db.session.add(tag)
                    db.session.flush()
                
                # Link tag to entry
                entry_tag = ResearchEntryTag(research_entry_id=entry.id, tag_id=tag.id)
                db.session.add(entry_tag)
        
        # Add linked items
        if data.get('linked_items'):
            for item in data['linked_items']:
                linked = LinkedLegislativeItem(
                    research_entry_id=entry.id,
                    item_type=item['item_type'].upper(),
                    external_item_id=str(item['external_item_id']),
                    source_module=item['source_module'],
                    notes=item.get('notes')
                )
                db.session.add(linked)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Research entry created successfully',
            'data': entry.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries', methods=['GET'])
@login_required
def list_research_entries():
    """List research entries with filtering and pagination"""
    try:
        # Get query parameters
        search = request.args.get('search', '').strip()
        tag = request.args.get('tag', '').strip()
        risk_level = request.args.get('risk_level', '').strip().upper()
        item_type = request.args.get('item_type', '').strip().upper()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        # Build query
        query = ResearchEntry.query.filter_by(is_deleted=False)
        
        # Apply filters
        if search:
            search_pattern = f'%{search}%'
            query = query.filter(
                or_(
                    ResearchEntry.title.ilike(search_pattern),
                    ResearchEntry.summary.ilike(search_pattern),
                    ResearchEntry.problem_statement.ilike(search_pattern)
                )
            )
        
        if tag:
            query = query.join(ResearchEntry.tags).join(ResearchEntryTag.tag).filter(
                ResearchTag.name.ilike(f'%{tag}%')
            )
        
        if risk_level and risk_level in ['LOW', 'MEDIUM', 'HIGH']:
            query = query.filter(ResearchEntry.risk_level == risk_level)
        
        if item_type:
            query = query.join(ResearchEntry.linked_items).filter(
                LinkedLegislativeItem.item_type == item_type
            )
        
        # Order by most recent
        query = query.order_by(ResearchEntry.created_at.desc())
        
        # Paginate
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'data': [entry.to_dict() for entry in pagination.items],
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total_pages': pagination.pages,
                'total_items': pagination.total
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries/<int:id>', methods=['GET'])
@login_required
def get_research_entry(id):
    """Get a single research entry"""
    try:
        entry = ResearchEntry.query.filter_by(id=id, is_deleted=False).first()
        
        if not entry:
            return jsonify({'error': 'Research entry not found'}), 404
        
        return jsonify({'data': entry.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries/<int:id>', methods=['PUT'])
@role_required('ADMIN', 'RESEARCHER')
def update_research_entry(id):
    """Update a research entry"""
    try:
        entry = ResearchEntry.query.filter_by(id=id, is_deleted=False).first()
        
        if not entry:
            return jsonify({'error': 'Research entry not found'}), 404
        
        # Check permissions
        if current_user.role not in ['ADMIN'] and entry.created_by_user_id != current_user.id:
            return jsonify({'error': 'You can only edit your own entries'}), 403
        
        data = request.get_json()
        
        # Update fields
        if 'title' in data:
            entry.title = data['title']
        if 'summary' in data:
            entry.summary = data['summary']
        if 'problem_statement' in data:
            entry.problem_statement = data['problem_statement']
        if 'objectives' in data:
            entry.objectives = data['objectives']
        if 'legal_basis' in data:
            entry.legal_basis = data['legal_basis']
        if 'data_sources' in data:
            entry.data_sources = data['data_sources']
        if 'impact_assessment' in data:
            entry.impact_assessment = data['impact_assessment']
        if 'risk_level' in data:
            entry.risk_level = data['risk_level'].upper()
        
        # Update tags if provided
        if 'tags' in data:
            # Remove existing tags
            ResearchEntryTag.query.filter_by(research_entry_id=entry.id).delete()
            
            # Add new tags
            for tag_name in data['tags']:
                tag = ResearchTag.query.filter_by(name=tag_name.lower()).first()
                if not tag:
                    tag = ResearchTag(name=tag_name.lower())
                    db.session.add(tag)
                    db.session.flush()
                
                entry_tag = ResearchEntryTag(research_entry_id=entry.id, tag_id=tag.id)
                db.session.add(entry_tag)
        
        entry.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Research entry updated successfully',
            'data': entry.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries/<int:id>', methods=['DELETE'])
@role_required('ADMIN')
def delete_research_entry(id):
    """Soft delete a research entry"""
    try:
        entry = ResearchEntry.query.filter_by(id=id, is_deleted=False).first()
        
        if not entry:
            return jsonify({'error': 'Research entry not found'}), 404
        
        entry.is_deleted = True
        entry.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'message': 'Research entry deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# TAG MANAGEMENT
# ============================================

@api_bp.route('/tags', methods=['GET'])
@login_required
def list_tags():
    """List all tags"""
    try:
        tags = ResearchTag.query.order_by(ResearchTag.name).all()
        return jsonify({
            'data': [tag.to_dict() for tag in tags]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/tags', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER')
def create_tag():
    """Create a new tag"""
    try:
        data = request.get_json()
        name = data.get('name', '').strip().lower()
        
        if not name:
            return jsonify({'error': 'Tag name is required'}), 400
        
        # Check if tag exists
        existing = ResearchTag.query.filter_by(name=name).first()
        if existing:
            return jsonify({'error': 'Tag already exists'}), 400
        
        tag = ResearchTag(name=name)
        db.session.add(tag)
        db.session.commit()
        
        return jsonify({
            'message': 'Tag created successfully',
            'data': tag.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@api_bp.route('/tags/<int:id>', methods=['DELETE'])
@role_required('ADMIN')
def delete_tag(id):
    """Delete a tag"""
    try:
        tag = ResearchTag.query.get(id)
        
        if not tag:
            return jsonify({'error': 'Tag not found'}), 404
        
        # Check if tag is in use
        in_use = ResearchEntryTag.query.filter_by(tag_id=id).count()
        if in_use > 0:
            return jsonify({'error': f'Tag is used by {in_use} research entries'}), 400
        
        db.session.delete(tag)
        db.session.commit()
        
        return jsonify({'message': 'Tag deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# LINKING WITH OTHER MODULES
# ============================================

@api_bp.route('/research-entries/<int:id>/link', methods=['POST'])
@role_required('ADMIN', 'RESEARCHER', 'COUNCILOR')
def link_item(id):
    """Link an external legislative item to a research entry"""
    try:
        entry = ResearchEntry.query.filter_by(id=id, is_deleted=False).first()
        
        if not entry:
            return jsonify({'error': 'Research entry not found'}), 404
        
        data = request.get_json()
        
        # Validate required fields
        required = ['item_type', 'external_item_id', 'source_module']
        if not all(field in data for field in required):
            return jsonify({'error': 'item_type, external_item_id, and source_module are required'}), 400
        
        # Create link
        linked = LinkedLegislativeItem(
            research_entry_id=id,
            item_type=data['item_type'].upper(),
            external_item_id=str(data['external_item_id']),
            source_module=data['source_module'],
            notes=data.get('notes')
        )
        
        db.session.add(linked)
        db.session.commit()
        
        return jsonify({
            'message': 'Item linked successfully',
            'data': linked.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries/by-linked-item', methods=['GET'])
@login_required
def get_by_linked_item():
    """Get research entries by linked item"""
    try:
        item_type = request.args.get('type', '').upper()
        item_id = request.args.get('id', '')
        
        if not item_type or not item_id:
            return jsonify({'error': 'Both type and id parameters are required'}), 400
        
        # Find linked items
        links = LinkedLegislativeItem.query.filter_by(
            item_type=item_type,
            external_item_id=str(item_id)
        ).all()
        
        # Get research entries
        entry_ids = [link.research_entry_id for link in links]
        entries = ResearchEntry.query.filter(
            ResearchEntry.id.in_(entry_ids),
            ResearchEntry.is_deleted == False
        ).all()
        
        return jsonify({
            'data': [entry.to_dict() for entry in entries]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/research-entries/by-ordinance/<int:ordinance_id>', methods=['GET'])
@login_required
def get_by_ordinance(ordinance_id):
    """Get research entries linked to an ordinance"""
    return get_by_type_and_id('ORDINANCE', ordinance_id)


@api_bp.route('/research-entries/by-resolution/<int:resolution_id>', methods=['GET'])
@login_required
def get_by_resolution(resolution_id):
    """Get research entries linked to a resolution"""
    return get_by_type_and_id('RESOLUTION', resolution_id)


@api_bp.route('/research-entries/by-hearing/<int:hearing_id>', methods=['GET'])
@login_required
def get_by_hearing(hearing_id):
    """Get research entries linked to a hearing"""
    return get_by_type_and_id('HEARING', hearing_id)


@api_bp.route('/research-entries/by-consultation/<int:consultation_id>', methods=['GET'])
@login_required
def get_by_consultation(consultation_id):
    """Get research entries linked to a consultation"""
    return get_by_type_and_id('CONSULTATION', consultation_id)


@api_bp.route('/research-entries/by-committee/<int:committee_id>', methods=['GET'])
@login_required
def get_by_committee(committee_id):
    """Get research entries linked to a committee"""
    return get_by_type_and_id('COMMITTEE', committee_id)


def get_by_type_and_id(item_type, item_id):
    """Helper function to get entries by type and id"""
    try:
        links = LinkedLegislativeItem.query.filter_by(
            item_type=item_type,
            external_item_id=str(item_id)
        ).all()
        
        entry_ids = [link.research_entry_id for link in links]
        entries = ResearchEntry.query.filter(
            ResearchEntry.id.in_(entry_ids),
            ResearchEntry.is_deleted == False
        ).all()
        
        return jsonify({
            'data': [entry.to_dict() for entry in entries]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/linked-items/<int:research_entry_id>', methods=['GET'])
@login_required
def get_linked_items(research_entry_id):
    """Get all linked items for a research entry"""
    try:
        entry = ResearchEntry.query.filter_by(id=research_entry_id, is_deleted=False).first()
        
        if not entry:
            return jsonify({'error': 'Research entry not found'}), 404
        
        links = LinkedLegislativeItem.query.filter_by(research_entry_id=research_entry_id).all()
        
        return jsonify({
            'data': [link.to_dict() for link in links]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================
# ANALYTICS ENDPOINTS
# ============================================

@api_bp.route('/analytics/research-by-tag', methods=['GET'])
@login_required
def analytics_by_tag():
    """Get count of research entries by tag"""
    try:
        results = db.session.query(
            ResearchTag.name,
            db.func.count(ResearchEntryTag.research_entry_id).label('count')
        ).join(
            ResearchEntryTag, ResearchTag.id == ResearchEntryTag.tag_id
        ).join(
            ResearchEntry, ResearchEntryTag.research_entry_id == ResearchEntry.id
        ).filter(
            ResearchEntry.is_deleted == False
        ).group_by(
            ResearchTag.name
        ).order_by(
            db.desc('count')
        ).all()
        
        data = [{'tag': row[0], 'count': row[1]} for row in results]
        
        return jsonify({'data': data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/analytics/research-by-risk-level', methods=['GET'])
@login_required
def analytics_by_risk_level():
    """Get count of research entries by risk level"""
    try:
        results = db.session.query(
            ResearchEntry.risk_level,
            db.func.count(ResearchEntry.id).label('count')
        ).filter(
            ResearchEntry.is_deleted == False
        ).group_by(
            ResearchEntry.risk_level
        ).all()
        
        data = [{'risk_level': row[0], 'count': row[1]} for row in results]
        
        return jsonify({'data': data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/analytics/research-by-year', methods=['GET'])
@login_required
def analytics_by_year():
    """Get count of research entries by year"""
    try:
        results = db.session.query(
            extract('year', ResearchEntry.created_at).label('year'),
            db.func.count(ResearchEntry.id).label('count')
        ).filter(
            ResearchEntry.is_deleted == False
        ).group_by(
            'year'
        ).order_by(
            'year'
        ).all()
        
        data = [{'year': int(row[0]), 'count': row[1]} for row in results]
        
        return jsonify({'data': data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
