# Legislative Research and Analysis Module

**LGU Legislative Information System - Research & Analysis Component**

A comprehensive Flask-based web application and REST API for managing legislative research entries, providing AI-powered assistance, and enabling integration with other legislative management modules.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Database Setup](#database-setup)
- [User Roles](#user-roles)
- [API Documentation](#api-documentation)
- [Frontend Pages](#frontend-pages)
- [Integration with Other Modules](#integration-with-other-modules)
- [AI Features](#ai-features)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

---

## 🎯 Overview

The Legislative Research and Analysis Module is part of the LGU 2 – Legislative Services cluster. It enables legislative staff to create, store, search, and analyze research entries that support ordinances, resolutions, hearings, consultations, and committees.

This module provides:
- **CRUD operations** for research entries
- **Tag-based categorization**
- **Risk assessment** tracking
- **Linking** to external legislative items
- **Analytics dashboard** with visualizations
- **AI-powered assistance** using Google Gemini for content generation and summarization

---

## ✨ Features

### Core Functionality
- ✅ User authentication and role-based authorization
- ✅ Create, read, update, and delete research entries
- ✅ Tag management and categorization
- ✅ Risk level assessment (Low, Medium, High)
- ✅ Link research entries to ordinances, resolutions, hearings, consultations, and committees
- ✅ Full-text search across research entries
- ✅ Filtering by tags, risk level, and linked item types

### Analytics & Reporting
- 📊 Research entries by tag
- 📊 Research entries by risk level
- 📊 Research entries by year
- 📊 Summary statistics dashboard

### AI Integration
- 🤖 AI-powered research summarization
- 🤖 Legal basis suggestions
- 🤖 Problem statement drafting assistance

---

## 🛠 Technology Stack

- **Backend**: Python 3.8+, Flask 3.0
- **Database**: SQLite (via SQLAlchemy)
- **Authentication**: Flask-Login, Flask-Bcrypt
- **AI**: Google Generative AI (Gemini)
- **Frontend**: HTML5, Tailwind CSS 4, Bootstrap Icons 1.13
- **JavaScript**: Vanilla JS (ES6+)

---

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd Legislative-Analysis-Research
```

### Step 2: Create a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Step 1: Create Environment File

Copy the example environment file:

```powershell
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

### Step 2: Configure Environment Variables

Edit the `.env` file and set the following variables:

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URI=sqlite:///legislative_research.db
GOOGLE_API_KEY=your-google-api-key-here
```

**Important Notes:**
- `SECRET_KEY`: Generate a strong random key for production
- `GOOGLE_API_KEY`: Obtain from [Google AI Studio](https://makersuite.google.com/app/apikey)

### Obtaining a Google API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy the key and paste it into your `.env` file

---

## 🚀 Running the Application

### Step 1: Initialize the Database

The database will be automatically created when you first run the application.

```bash
python app.py
```

This will:
- Create the SQLite database file
- Generate all necessary tables
- Start the Flask development server

### Step 2: Access the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

### Step 3: Create Your First User

1. Click "Register here" on the login page
2. Fill in the registration form
3. Select an appropriate role (start with ADMIN for testing)
4. Login with your credentials

---

## 💾 Database Setup

The application uses SQLite with SQLAlchemy ORM. The database is automatically created on first run.

### Database Models

1. **User** - Authentication and authorization
2. **ResearchEntry** - Main research entries
3. **ResearchTag** - Tags for categorization
4. **ResearchEntryTag** - Many-to-many relationship between entries and tags
5. **LinkedLegislativeItem** - Links to external legislative items

### Manual Database Reset (if needed)

```bash
# Delete the database file
Remove-Item legislative_research.db  # Windows
rm legislative_research.db           # Linux/Mac

# Restart the application to recreate
python app.py
```

---

## 👥 User Roles

The system supports four user roles:

### 1. ADMIN
- Full access to all features
- Can create, edit, and delete any research entry
- Can manage tags
- Can view analytics

### 2. RESEARCHER
- Can create and edit own research entries
- Can create tags and links
- Can view all entries and analytics

### 3. COUNCILOR
- Can view all research entries
- Can create view-only links
- Can access analytics
- Cannot delete entries

### 4. VIEWER
- Read-only access
- Can view research entries
- Can search and filter
- Cannot create or edit

---

## 📚 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Authentication

All API endpoints (except `/auth/register` and `/auth/login`) require authentication. Use session-based authentication or include credentials in requests.

---

### Authentication Endpoints

#### Register User
```http
POST /auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword",
  "role": "RESEARCHER"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "RESEARCHER",
    "created_at": "2025-01-01T00:00:00",
    "updated_at": "2025-01-01T00:00:00"
  }
}
```

#### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword",
  "remember": false
}
```

#### Logout
```http
POST /auth/logout
```

---

### Research Entry Endpoints

#### Create Research Entry
```http
POST /api/research-entries
Content-Type: application/json
Authorization: Required (ADMIN or RESEARCHER)

{
  "title": "Youth Employment Program Research",
  "summary": "Analysis of youth unemployment and proposed interventions",
  "problem_statement": "High youth unemployment rate in the municipality...",
  "objectives": "To identify root causes and propose legislative solutions",
  "legal_basis": "1987 Constitution Article II Section 9...",
  "data_sources": "PSA Labor Force Survey, Municipal Employment Office",
  "impact_assessment": "Expected to reduce youth unemployment by 15%",
  "risk_level": "MEDIUM",
  "tags": ["employment", "youth", "economic development"],
  "linked_items": [
    {
      "item_type": "ORDINANCE",
      "external_item_id": "123",
      "source_module": "ORD_TRACKING"
    }
  ]
}
```

#### List Research Entries
```http
GET /api/research-entries?search=youth&tag=employment&risk_level=MEDIUM&page=1&per_page=20
Authorization: Required
```

**Query Parameters:**
- `search` - Keyword search in title, summary, problem statement
- `tag` - Filter by tag name
- `risk_level` - Filter by risk level (LOW, MEDIUM, HIGH)
- `item_type` - Filter by linked item type
- `page` - Page number (default: 1)
- `per_page` - Items per page (default: 20)

**Response:**
```json
{
  "data": [
    {
      "id": 1,
      "title": "Youth Employment Program Research",
      "summary": "...",
      "risk_level": "MEDIUM",
      "created_by": {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "role": "RESEARCHER"
      },
      "tags": [
        { "id": 1, "name": "employment" },
        { "id": 2, "name": "youth" }
      ],
      "linked_items": [...],
      "created_at": "2025-01-01T00:00:00",
      "updated_at": "2025-01-01T00:00:00"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total_pages": 5,
    "total_items": 98
  }
}
```

#### Get Single Research Entry
```http
GET /api/research-entries/{id}
Authorization: Required
```

#### Update Research Entry
```http
PUT /api/research-entries/{id}
Content-Type: application/json
Authorization: Required (ADMIN or entry creator)

{
  "title": "Updated Title",
  "summary": "Updated summary",
  "risk_level": "HIGH",
  "tags": ["employment", "youth", "policy"]
}
```

#### Delete Research Entry (Soft Delete)
```http
DELETE /api/research-entries/{id}
Authorization: Required (ADMIN only)
```

---

### Tag Management Endpoints

#### List All Tags
```http
GET /api/tags
Authorization: Required
```

#### Create Tag
```http
POST /api/tags
Content-Type: application/json
Authorization: Required (ADMIN or RESEARCHER)

{
  "name": "education"
}
```

#### Delete Tag
```http
DELETE /api/tags/{id}
Authorization: Required (ADMIN only)
```

---

### Linking Endpoints

#### Link Item to Research Entry
```http
POST /api/research-entries/{id}/link
Content-Type: application/json
Authorization: Required (ADMIN, RESEARCHER, or COUNCILOR)

{
  "item_type": "ORDINANCE",
  "external_item_id": "456",
  "source_module": "ORD_TRACKING",
  "notes": "Primary ordinance for this research"
}
```

**Valid `item_type` values:**
- `ORDINANCE`
- `RESOLUTION`
- `HEARING`
- `CONSULTATION`
- `COMMITTEE`

#### Get Research Entries by Linked Item
```http
GET /api/research-entries/by-linked-item?type=ORDINANCE&id=123
Authorization: Required
```

#### Convenience Endpoints

```http
GET /api/research-entries/by-ordinance/{ordinance_id}
GET /api/research-entries/by-resolution/{resolution_id}
GET /api/research-entries/by-hearing/{hearing_id}
GET /api/research-entries/by-consultation/{consultation_id}
GET /api/research-entries/by-committee/{committee_id}
```

#### Get All Linked Items for a Research Entry
```http
GET /api/linked-items/{research_entry_id}
Authorization: Required
```

---

### Analytics Endpoints

#### Research Entries by Tag
```http
GET /api/analytics/research-by-tag
Authorization: Required
```

**Response:**
```json
{
  "data": [
    { "tag": "health", "count": 15 },
    { "tag": "education", "count": 12 },
    { "tag": "infrastructure", "count": 8 }
  ]
}
```

#### Research Entries by Risk Level
```http
GET /api/analytics/research-by-risk-level
Authorization: Required
```

**Response:**
```json
{
  "data": [
    { "risk_level": "LOW", "count": 20 },
    { "risk_level": "MEDIUM", "count": 15 },
    { "risk_level": "HIGH", "count": 5 }
  ]
}
```

#### Research Entries by Year
```http
GET /api/analytics/research-by-year
Authorization: Required
```

**Response:**
```json
{
  "data": [
    { "year": 2023, "count": 12 },
    { "year": 2024, "count": 28 },
    { "year": 2025, "count": 15 }
  ]
}
```

---

### AI Endpoints

#### Summarize Research
```http
POST /api/ai/summarize-research
Content-Type: application/json
Authorization: Required (ADMIN, RESEARCHER, or COUNCILOR)

{
  "title": "Youth Employment Program Research",
  "problem_statement": "...",
  "objectives": "...",
  "impact_assessment": "..."
}
```

**Response:**
```json
{
  "success": true,
  "summary": "This research examines youth unemployment challenges..."
}
```

#### Suggest Legal Basis
```http
POST /api/ai/suggest-legal-basis
Content-Type: application/json
Authorization: Required (ADMIN, RESEARCHER, or COUNCILOR)

{
  "topic": "Youth Employment Program",
  "problem_statement": "High youth unemployment..."
}
```

**Response:**
```json
{
  "success": true,
  "suggestions": "1. 1987 Constitution Article II Section 9...\n2. Republic Act 10396..."
}
```

#### Draft Problem Statement
```http
POST /api/ai/draft-problem-statement
Content-Type: application/json
Authorization: Required (ADMIN or RESEARCHER)

{
  "topic": "Waste Management",
  "context": "Increasing waste generation in urban areas"
}
```

---

## 🖥 Frontend Pages

### 1. Login Page (`/auth/login`)
- Email and password authentication
- Remember me option
- Link to registration

### 2. Registration Page (`/auth/register`)
- User registration form
- Role selection
- Email validation

### 3. Research List Page (`/research`)
- Searchable list of research entries
- Filtering by tag and risk level
- Pagination
- Quick view cards with summary

### 4. Research Detail Page (`/research/{id}`)
- Full research entry details
- AI summary generation button
- Linked items display
- Edit button (if authorized)

### 5. Research Form Page (`/research/new` and `/research/{id}/edit`)
- Create and edit research entries
- Tag selection
- AI assistance for problem statements
- AI legal basis suggestions

### 6. Analytics Dashboard (`/analytics`)
- Summary statistics cards
- Bar charts for tag distribution
- Risk level visualization
- Yearly trend analysis

---

## 🔗 Integration with Other Modules

This module is designed to integrate with other LGU Legislative Services modules:

### For Other Modules to Call This Module

#### Get Research for an Ordinance
```http
GET http://localhost:5000/api/research-entries/by-ordinance/123
```

#### Link Research to Your Item
```http
POST http://localhost:5000/api/research-entries/{research_id}/link
Content-Type: application/json

{
  "item_type": "HEARING",
  "external_item_id": "789",
  "source_module": "HEARING_MGMT"
}
```

### For This Module to Call Other Modules

When displaying linked items, this module stores:
- `item_type` - Type of external item
- `external_item_id` - ID in the external system
- `source_module` - Module identifier

Other modules can provide webhooks or APIs that this module can call to get full details of linked items.

---

## 🤖 AI Features

### Setup Requirements

1. Obtain a Google API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Add the key to your `.env` file:
   ```
   GOOGLE_API_KEY=your-api-key-here
   ```

### Available AI Features

#### 1. Research Summarization
- Automatically generates executive summaries
- Based on problem statement, objectives, and impact assessment
- Accessible from research detail page

#### 2. Legal Basis Suggestions
- AI suggests relevant constitutional provisions
- Identifies applicable national laws (RAs, EOs)
- References Local Government Code provisions
- Available in the research form

#### 3. Problem Statement Drafting
- Helps draft clear, structured problem statements
- Considers topic and context
- Interactive modal in the research form

### AI Service Architecture

The AI service is implemented as a singleton (`services/ai_service.py`) that:
- Initializes the Google Gemini client
- Provides methods for different AI operations
- Handles errors gracefully
- Returns structured responses

---

## 📁 Project Structure

```
Legislative-Analysis-Research/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── models.py                   # SQLAlchemy database models
├── auth_utils.py               # Authentication decorators
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
│
├── routes/                    # Blueprint routes
│   ├── auth.py               # Authentication routes
│   ├── api.py                # REST API endpoints
│   ├── ai_routes.py          # AI-powered endpoints
│   └── research.py           # Web page routes
│
├── services/                  # Business logic services
│   └── ai_service.py         # Google Gemini integration
│
└── templates/                 # HTML templates
    ├── base.html             # Base template with navigation
    ├── login.html            # Login page
    ├── register.html         # Registration page
    ├── research_list.html    # Research entries list
    ├── research_detail.html  # Research entry detail
    ├── research_form.html    # Create/edit form
    └── analytics.html        # Analytics dashboard
```

---

## 🧪 Testing the Application

### Manual Testing Workflow

1. **Register a user** with ADMIN role
2. **Create tags**: health, education, infrastructure
3. **Create a research entry** with:
   - Complete all fields
   - Select multiple tags
   - Set risk level
4. **Test AI features**:
   - Generate AI summary on detail page
   - Use AI assist for problem statement
   - Request legal basis suggestions
5. **Link to external items**:
   - Create links to test ordinances/resolutions
6. **View analytics**:
   - Check dashboard visualizations
7. **Test search and filtering**:
   - Search by keywords
   - Filter by tags and risk level

### API Testing with cURL

```powershell
# Register
curl -X POST http://localhost:5000/auth/register `
  -H "Content-Type: application/json" `
  -d '{\"name\":\"Test User\",\"email\":\"test@example.com\",\"password\":\"password123\",\"role\":\"ADMIN\"}'

# Login
curl -X POST http://localhost:5000/auth/login `
  -H "Content-Type: application/json" `
  -d '{\"email\":\"test@example.com\",\"password\":\"password123\"}' `
  -c cookies.txt

# Create Entry
curl -X POST http://localhost:5000/api/research-entries `
  -H "Content-Type: application/json" `
  -b cookies.txt `
  -d '{\"title\":\"Test Research\",\"summary\":\"Test summary\",\"risk_level\":\"LOW\"}'
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. Import Errors
**Problem:** `ImportError: No module named 'flask'`  
**Solution:** Ensure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

#### 2. Database Errors
**Problem:** Database file is locked  
**Solution:** Close all connections and restart the application

#### 3. AI Features Not Working
**Problem:** "AI service is not configured"  
**Solution:** Verify `GOOGLE_API_KEY` is set in `.env` file

#### 4. Port Already in Use
**Problem:** `Address already in use`  
**Solution:** Change the port in `app.py` or kill the process using port 5000

---

## 📝 Development Notes

### Adding New Features

1. **New API Endpoint:**
   - Add route to `routes/api.py`
   - Add authentication decorator
   - Update API documentation in README

2. **New Database Model:**
   - Add model to `models.py`
   - Delete database file to recreate with new schema
   - Update affected routes

3. **New Frontend Page:**
   - Create template in `templates/`
   - Add route in `routes/research.py`
   - Update navigation in `base.html`

### Code Style Guidelines

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Use type hints where appropriate

---

## 👨‍💻 Contributing

This is a student project for the LGU Legislative Information System. If you're part of the development team:

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit for review

---

## 📄 License

This project is developed as part of an academic requirement. All rights reserved.

---

## 📞 Support

For questions or issues:
- Check this README first
- Review the API documentation
- Contact your project supervisor
- Consult with other module teams for integration questions

---

## 🎓 Academic Context

**Course:** LGU Information Systems Development  
**Module:** Legislative Research and Analysis  
**Cluster:** LGU 2 – Legislative Services  

**Related Modules:**
1. Ordinance and Resolution Tracking
2. Session and Meeting Management
3. Legislative Agenda and Calendar
4. Committee Management System
5. Voting and Decision-Making System
6. Legislative Records Management
7. Public Hearing Management
8. Legislative Archives
9. Public Consultation Management

---

**Version:** 1.0.0  
**Last Updated:** November 2025

---

## 🚀 Quick Start Commands

```bash
# Setup
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your settings

# Run
python app.py

# Access
http://localhost:5000
```

---

**Happy Coding! 🎉**
