from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user, login_required
from auth_utils import role_required

research_bp = Blueprint('research', __name__)

@research_bp.route('/')
def index():
    """Home page - redirect to research list"""
    if current_user.is_authenticated:
        return redirect(url_for('research.list_research'))
    return redirect(url_for('auth.login'))


@research_bp.route('/research')
@login_required
def list_research():
    """Research list page"""
    return render_template('research_list.html')


@research_bp.route('/research/<int:id>')
@login_required
def view_research(id):
    """Research detail page"""
    return render_template('research_detail.html', research_id=id)


@research_bp.route('/research/new')
@role_required('ADMIN', 'RESEARCHER')
def create_research():
    """Create research page"""
    return render_template('research_form.html', mode='create')


@research_bp.route('/research/<int:id>/edit')
@role_required('ADMIN', 'RESEARCHER')
def edit_research(id):
    """Edit research page"""
    return render_template('research_form.html', mode='edit', research_id=id)


@research_bp.route('/analytics')
@login_required
def analytics():
    """Analytics dashboard page"""
    return render_template('analytics.html')
