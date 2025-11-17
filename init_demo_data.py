"""
Database initialization script
Creates initial demo data for testing the application
"""

from app import create_app
from models import db, User, ResearchEntry, ResearchTag, ResearchEntryTag, LinkedLegislativeItem

def init_demo_data():
    """Initialize database with demo data"""
    app = create_app()
    
    with app.app_context():
        # Check if data already exists
        if User.query.count() > 0:
            print("Database already contains data. Skipping initialization.")
            return
        
        print("Creating demo data...")
        
        # Create demo users
        admin = User(name="Admin User", email="admin@lgu.gov.ph", role="ADMIN")
        admin.set_password("admin123")
        
        researcher = User(name="Research Staff", email="researcher@lgu.gov.ph", role="RESEARCHER")
        researcher.set_password("researcher123")
        
        councilor = User(name="Council Member", email="councilor@lgu.gov.ph", role="COUNCILOR")
        councilor.set_password("councilor123")
        
        viewer = User(name="Public Viewer", email="viewer@lgu.gov.ph", role="VIEWER")
        viewer.set_password("viewer123")
        
        db.session.add_all([admin, researcher, councilor, viewer])
        db.session.commit()
        
        print("✓ Created 4 demo users")
        
        # Create demo tags
        tags_data = [
            "health", "education", "infrastructure", "public safety",
            "environment", "social welfare", "economic development",
            "transportation", "youth", "senior citizens"
        ]
        
        tags = []
        for tag_name in tags_data:
            tag = ResearchTag(name=tag_name)
            tags.append(tag)
            db.session.add(tag)
        
        db.session.commit()
        print(f"✓ Created {len(tags)} demo tags")
        
        # Create demo research entries
        entries_data = [
            {
                "title": "Comprehensive Health Care Program for Barangay Residents",
                "summary": "Research on establishing accessible healthcare facilities in underserved barangays",
                "problem_statement": "Many barangays lack adequate healthcare facilities, forcing residents to travel long distances for basic medical services. This results in delayed treatment and increased health risks.",
                "objectives": "1. Identify underserved barangays\n2. Assess healthcare needs\n3. Propose sustainable healthcare solutions\n4. Estimate budget requirements",
                "legal_basis": "1987 Constitution Article II, Section 15 - Right to Health\nRepublic Act 7160 - Local Government Code of 1991, Section 17\nRepublic Act 11223 - Universal Health Care Act",
                "data_sources": "Department of Health records, Barangay Health Statistics, Municipal Health Office reports",
                "impact_assessment": "Expected to improve healthcare access for 15,000 residents, reduce travel time by 60%, and decrease preventable diseases by 30%",
                "risk_level": "HIGH",
                "tags": ["health", "social welfare"]
            },
            {
                "title": "Public School Infrastructure Improvement Plan",
                "summary": "Assessment of public school facilities and proposed improvements",
                "problem_statement": "Several public schools in the municipality have deteriorating infrastructure, including classrooms, toilets, and learning facilities, affecting the quality of education.",
                "objectives": "1. Conduct structural assessment of all public schools\n2. Prioritize urgent repairs\n3. Develop phased improvement plan\n4. Identify funding sources",
                "legal_basis": "1987 Constitution Article XIV - Education\nRepublic Act 10533 - Enhanced Basic Education Act\nDepartment of Education Order No. 24, s. 2015",
                "data_sources": "DepEd Division Office reports, School facility assessments, Parent-Teacher Association surveys",
                "impact_assessment": "Will benefit 8,000 students across 12 schools, improve learning environment, and comply with DepEd standards",
                "risk_level": "HIGH",
                "tags": ["education", "infrastructure"]
            },
            {
                "title": "Youth Employment and Skills Development Program",
                "summary": "Initiative to address youth unemployment through skills training and job placement",
                "problem_statement": "Youth unemployment rate in the municipality is at 18%, significantly higher than the national average. Many young people lack marketable skills.",
                "objectives": "1. Conduct youth employment survey\n2. Identify in-demand skills in local industries\n3. Partner with TESDA for training programs\n4. Establish job placement assistance",
                "legal_basis": "Republic Act 10396 - Recognizing the Rights of the Youth\nRepublic Act 11230 - Community Service Act for Graduating Students\nLocal Government Code Section 16",
                "data_sources": "Municipal Employment Office, Youth Organizations, TESDA Provincial Office, Business Sector Survey",
                "impact_assessment": "Target to train 500 youth annually, expected 60% employment rate within 6 months of training completion",
                "risk_level": "MEDIUM",
                "tags": ["youth", "economic development"]
            },
            {
                "title": "Solid Waste Management and Recycling Program",
                "summary": "Comprehensive waste management system with focus on waste segregation and recycling",
                "problem_statement": "Current waste management practices are inadequate, with low compliance on waste segregation and lack of recycling facilities.",
                "objectives": "1. Establish materials recovery facilities\n2. Implement strict waste segregation\n3. Develop composting program\n4. Create livelihood opportunities from recyclables",
                "legal_basis": "Republic Act 9003 - Ecological Solid Waste Management Act\nDENR Administrative Order 2001-34\nLocal Government Code Section 17",
                "data_sources": "Municipal Environment Office, Barangay waste collection data, Waste characterization study",
                "impact_assessment": "Expected to divert 40% of waste from landfill, reduce collection costs by 25%, create 20 green jobs",
                "risk_level": "MEDIUM",
                "tags": ["environment", "public safety"]
            },
            {
                "title": "Senior Citizens Welfare and Support Services",
                "summary": "Enhanced programs and services for the growing senior citizen population",
                "problem_statement": "The senior citizen population has increased by 35% in the last 5 years, but existing support services are insufficient.",
                "objectives": "1. Expand senior citizen benefits\n2. Establish senior citizen center\n3. Provide regular health check-ups\n4. Create social activities and programs",
                "legal_basis": "Republic Act 9994 - Expanded Senior Citizens Act\nRepublic Act 10645 - Senior Citizens Amendment Act\nLocal Government Code provisions on social welfare",
                "data_sources": "Municipal Social Welfare Office, Senior Citizen Association records, Health Office data",
                "impact_assessment": "Will serve 2,500 senior citizens, improve quality of life, strengthen social connections",
                "risk_level": "LOW",
                "tags": ["senior citizens", "social welfare", "health"]
            }
        ]
        
        for i, entry_data in enumerate(entries_data):
            # Create entry
            entry = ResearchEntry(
                title=entry_data["title"],
                summary=entry_data["summary"],
                problem_statement=entry_data["problem_statement"],
                objectives=entry_data["objectives"],
                legal_basis=entry_data["legal_basis"],
                data_sources=entry_data["data_sources"],
                impact_assessment=entry_data["impact_assessment"],
                risk_level=entry_data["risk_level"],
                created_by_user_id=researcher.id
            )
            db.session.add(entry)
            db.session.flush()
            
            # Add tags
            for tag_name in entry_data["tags"]:
                tag = next((t for t in tags if t.name == tag_name), None)
                if tag:
                    entry_tag = ResearchEntryTag(research_entry_id=entry.id, tag_id=tag.id)
                    db.session.add(entry_tag)
            
            # Add some linked items
            if i % 2 == 0:
                link = LinkedLegislativeItem(
                    research_entry_id=entry.id,
                    item_type="ORDINANCE",
                    external_item_id=str(100 + i),
                    source_module="ORD_TRACKING",
                    notes="Primary ordinance for implementation"
                )
                db.session.add(link)
        
        db.session.commit()
        print(f"✓ Created {len(entries_data)} demo research entries")
        
        print("\n" + "="*60)
        print("Demo data created successfully!")
        print("="*60)
        print("\nDemo User Accounts:")
        print("-" * 60)
        print("Role        | Email                    | Password")
        print("-" * 60)
        print("ADMIN       | admin@lgu.gov.ph         | admin123")
        print("RESEARCHER  | researcher@lgu.gov.ph    | researcher123")
        print("COUNCILOR   | councilor@lgu.gov.ph     | councilor123")
        print("VIEWER      | viewer@lgu.gov.ph        | viewer123")
        print("-" * 60)
        print("\nYou can now login at: http://localhost:5000")
        print("="*60)

if __name__ == '__main__':
    init_demo_data()
