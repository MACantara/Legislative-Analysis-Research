from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask_bcrypt import Bcrypt
from datetime import datetime

db = SQLAlchemy()
bcrypt = Bcrypt()

class User(UserMixin, db.Model):
    """User model for authentication and authorization"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='VIEWER')  # ADMIN, RESEARCHER, COUNCILOR, VIEWER
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    research_entries = db.relationship('ResearchEntry', back_populates='creator', lazy='dynamic')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        """Check if password matches hash"""
        return bcrypt.check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class ResearchTag(db.Model):
    """Tags for categorizing research entries"""
    __tablename__ = 'research_tags'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False, index=True)
    
    # Relationships
    research_entries = db.relationship('ResearchEntryTag', back_populates='tag', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert tag to dictionary"""
        return {
            'id': self.id,
            'name': self.name
        }


class ResearchEntry(db.Model):
    """Main research entry model"""
    __tablename__ = 'research_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    summary = db.Column(db.Text)
    problem_statement = db.Column(db.Text)
    objectives = db.Column(db.Text)
    legal_basis = db.Column(db.Text)
    data_sources = db.Column(db.Text)
    impact_assessment = db.Column(db.Text)
    risk_level = db.Column(db.String(20), default='LOW')  # LOW, MEDIUM, HIGH
    created_by_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False, index=True)
    
    # Relationships
    creator = db.relationship('User', back_populates='research_entries')
    tags = db.relationship('ResearchEntryTag', back_populates='research_entry', cascade='all, delete-orphan')
    linked_items = db.relationship('LinkedLegislativeItem', back_populates='research_entry', cascade='all, delete-orphan')
    
    def to_dict(self, include_tags=True, include_links=True):
        """Convert research entry to dictionary"""
        data = {
            'id': self.id,
            'title': self.title,
            'summary': self.summary,
            'problem_statement': self.problem_statement,
            'objectives': self.objectives,
            'legal_basis': self.legal_basis,
            'data_sources': self.data_sources,
            'impact_assessment': self.impact_assessment,
            'risk_level': self.risk_level,
            'created_by': self.creator.to_dict() if self.creator else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'is_deleted': self.is_deleted
        }
        
        if include_tags:
            data['tags'] = [tag.tag.to_dict() for tag in self.tags]
        
        if include_links:
            data['linked_items'] = [link.to_dict() for link in self.linked_items]
        
        return data


class ResearchEntryTag(db.Model):
    """Many-to-many relationship between research entries and tags"""
    __tablename__ = 'research_entry_tags'
    
    id = db.Column(db.Integer, primary_key=True)
    research_entry_id = db.Column(db.Integer, db.ForeignKey('research_entries.id'), nullable=False)
    tag_id = db.Column(db.Integer, db.ForeignKey('research_tags.id'), nullable=False)
    
    # Relationships
    research_entry = db.relationship('ResearchEntry', back_populates='tags')
    tag = db.relationship('ResearchTag', back_populates='research_entries')
    
    # Unique constraint
    __table_args__ = (db.UniqueConstraint('research_entry_id', 'tag_id', name='_research_tag_uc'),)


class LinkedLegislativeItem(db.Model):
    """Links between research entries and external legislative items"""
    __tablename__ = 'linked_legislative_items'
    
    id = db.Column(db.Integer, primary_key=True)
    research_entry_id = db.Column(db.Integer, db.ForeignKey('research_entries.id'), nullable=False)
    item_type = db.Column(db.String(50), nullable=False, index=True)  # ORDINANCE, RESOLUTION, HEARING, CONSULTATION, COMMITTEE
    external_item_id = db.Column(db.String(100), nullable=False, index=True)
    source_module = db.Column(db.String(100), nullable=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationships
    research_entry = db.relationship('ResearchEntry', back_populates='linked_items')
    
    def to_dict(self):
        """Convert linked item to dictionary"""
        return {
            'id': self.id,
            'research_entry_id': self.research_entry_id,
            'item_type': self.item_type,
            'external_item_id': self.external_item_id,
            'source_module': self.source_module,
            'notes': self.notes,
            'created_at': self.created_at.isoformat()
        }
