from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Register a new user"""
    if request.method == 'GET':
        return render_template('register.html')
    
    try:
        data = request.get_json() if request.is_json else request.form
        
        # Validate required fields
        name = data.get('name', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        role = data.get('role', 'VIEWER').upper()
        
        if not all([name, email, password]):
            if request.is_json:
                return jsonify({'error': 'Name, email, and password are required'}), 400
            flash('All fields are required', 'error')
            return redirect(url_for('auth.register'))
        
        # Validate role
        valid_roles = ['ADMIN', 'RESEARCHER', 'COUNCILOR', 'VIEWER']
        if role not in valid_roles:
            role = 'VIEWER'
        
        # Check if user already exists
        if User.query.filter_by(email=email).first():
            if request.is_json:
                return jsonify({'error': 'Email already registered'}), 400
            flash('Email already registered', 'error')
            return redirect(url_for('auth.register'))
        
        # Create new user
        user = User(name=name, email=email, role=role)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        if request.is_json:
            return jsonify({
                'message': 'User registered successfully',
                'user': user.to_dict()
            }), 201
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
        
    except Exception as e:
        db.session.rollback()
        if request.is_json:
            return jsonify({'error': str(e)}), 500
        flash(f'Registration error: {str(e)}', 'error')
        return redirect(url_for('auth.register'))


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login user"""
    if current_user.is_authenticated:
        return redirect(url_for('research.list_research'))
    
    if request.method == 'GET':
        return render_template('login.html')
    
    try:
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        remember = data.get('remember', False)
        
        if not all([email, password]):
            if request.is_json:
                return jsonify({'error': 'Email and password are required'}), 400
            flash('Email and password are required', 'error')
            return redirect(url_for('auth.login'))
        
        # Find user
        user = User.query.filter_by(email=email).first()
        
        if not user or not user.check_password(password):
            if request.is_json:
                return jsonify({'error': 'Invalid email or password'}), 401
            flash('Invalid email or password', 'error')
            return redirect(url_for('auth.login'))
        
        # Login user
        login_user(user, remember=remember)
        
        if request.is_json:
            return jsonify({
                'message': 'Login successful',
                'user': user.to_dict()
            }), 200
        
        flash('Login successful!', 'success')
        next_page = request.args.get('next')
        return redirect(next_page) if next_page else redirect(url_for('research.list_research'))
        
    except Exception as e:
        if request.is_json:
            return jsonify({'error': str(e)}), 500
        flash(f'Login error: {str(e)}', 'error')
        return redirect(url_for('auth.login'))


@auth_bp.route('/logout', methods=['GET', 'POST'])
@login_required
def logout():
    """Logout user"""
    logout_user()
    
    if request.is_json:
        return jsonify({'message': 'Logout successful'}), 200
    
    flash('You have been logged out', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/me', methods=['GET'])
@login_required
def get_current_user():
    """Get current user info"""
    return jsonify(current_user.to_dict()), 200
