# System Architecture and Data Flow

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE LAYER                      │
├─────────────────────────────────────────────────────────────────┤
│  Login/Register  │  Research List  │  Detail  │  Form  │ Analytics│
│  (HTML/CSS/JS)   │  (Search/Filter)│  (View)  │ (CRUD) │ (Charts) │
└─────────────┬───────────────────────────────────────┬───────────┘
              │                                        │
              │  HTTP Requests (JSON/Form Data)       │
              ▼                                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK APPLICATION LAYER                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ Auth Routes  │  │  Web Routes  │  │  API Routes  │          │
│  │ /auth/*      │  │ /research/*  │  │ /api/*       │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                  │                  │                   │
│         └──────────────────┴──────────────────┘                   │
│                            │                                      │
│         ┌──────────────────┴──────────────────┐                  │
│         │                                      │                   │
│  ┌──────▼──────┐  ┌──────────────┐  ┌────────▼──────┐          │
│  │  Auth Utils │  │  AI Service  │  │  Role Guard   │          │
│  │  (Decorators)│  │  (Gemini)    │  │  (Permission) │          │
│  └─────────────┘  └──────┬───────┘  └───────────────┘          │
│                           │                                       │
└───────────────────────────┼───────────────────────────────────────┘
                            │
              ┌─────────────┴─────────────┐
              │                            │
              ▼                            ▼
┌─────────────────────────┐    ┌─────────────────────┐
│   SQLAlchemy ORM        │    │  Google Gemini API  │
│   (Database Layer)      │    │  (AI Service)       │
└──────────┬──────────────┘    └─────────────────────┘
           │
           ▼
┌─────────────────────────┐
│   SQLite Database       │
│   ┌─────────────────┐   │
│   │ users           │   │
│   │ research_entries│   │
│   │ research_tags   │   │
│   │ research_entry_ │   │
│   │   tags          │   │
│   │ linked_items    │   │
│   └─────────────────┘   │
└─────────────────────────┘
```

## 🔄 Request Flow Examples

### 1. User Login Flow

```
User Browser
     │
     │ 1. Submit login form (email/password)
     ▼
Auth Routes (/auth/login)
     │
     │ 2. Validate credentials
     ▼
User Model
     │
     │ 3. Check password hash
     ▼
Flask-Login
     │
     │ 4. Create session
     ▼
User Browser
     │ 5. Set session cookie
     │ 6. Redirect to research list
```

### 2. Create Research Entry Flow

```
User Browser
     │
     │ 1. Submit form with research data + tags
     ▼
API Routes (/api/research-entries POST)
     │
     │ 2. Check authentication
     ▼
@role_required('ADMIN', 'RESEARCHER')
     │
     │ 3. Validate data
     ▼
ResearchEntry Model
     │
     │ 4. Create entry in database
     ▼
ResearchTag Model
     │
     │ 5. Find/create tags
     ▼
ResearchEntryTag Model
     │
     │ 6. Link tags to entry
     ▼
Database Commit
     │
     │ 7. Return JSON response
     ▼
User Browser
     │ 8. Display success message
     │ 9. Redirect to detail page
```

### 3. AI Summary Generation Flow

```
User Browser
     │
     │ 1. Click "Generate AI Summary"
     ▼
AI Routes (/api/ai/summarize-research POST)
     │
     │ 2. Check authentication & role
     ▼
AI Service (ai_service.py)
     │
     │ 3. Build prompt from research data
     ▼
Google Gemini API
     │
     │ 4. Generate summary
     ▼
AI Service
     │
     │ 5. Format response
     ▼
User Browser
     │ 6. Display summary in modal
```

### 4. Search and Filter Flow

```
User Browser
     │
     │ 1. Enter search term, select filters
     ▼
Research List Page (JavaScript)
     │
     │ 2. Build query parameters
     ▼
API Routes (/api/research-entries GET)
     │
     │ 3. Parse query params
     ▼
Database Query (SQLAlchemy)
     │
     │ 4. Apply filters (search, tag, risk)
     │ 5. Order by date
     │ 6. Paginate results
     ▼
JSON Response
     │
     │ 7. Return entries + pagination
     ▼
User Browser
     │ 8. Render entry cards
     │ 9. Display pagination controls
```

### 5. External Module Integration Flow

```
External Module (e.g., Ordinance Tracking)
     │
     │ 1. User views Ordinance #123
     ▼
Module JavaScript
     │
     │ 2. Fetch related research
     │    GET /api/research-entries/by-ordinance/123
     ▼
API Routes
     │
     │ 3. Query linked items
     ▼
LinkedLegislativeItem Model
     │
     │ 4. Find links where:
     │    - item_type = 'ORDINANCE'
     │    - external_item_id = '123'
     ▼
ResearchEntry Model
     │
     │ 5. Get full research entries
     ▼
JSON Response
     │
     │ 6. Return research data
     ▼
External Module
     │ 7. Display research in widget/section
```

## 🗄️ Database Schema

```
┌─────────────────────┐
│      users          │
├─────────────────────┤
│ id (PK)             │
│ name                │
│ email (UNIQUE)      │
│ password_hash       │
│ role                │
│ created_at          │
│ updated_at          │
└──────────┬──────────┘
           │ 1:N
           │ created_by_user_id
           ▼
┌─────────────────────────┐
│   research_entries      │
├─────────────────────────┤
│ id (PK)                 │
│ title                   │
│ summary                 │
│ problem_statement       │
│ objectives              │
│ legal_basis             │
│ data_sources            │
│ impact_assessment       │
│ risk_level              │
│ created_by_user_id (FK) │
│ created_at              │
│ updated_at              │
│ is_deleted              │
└──────────┬──────────────┘
           │
           │ 1:N
           ├──────────────────────┐
           │                      │
           ▼                      ▼
┌──────────────────────┐  ┌────────────────────────┐
│ research_entry_tags  │  │ linked_legislative_    │
├──────────────────────┤  │      items             │
│ id (PK)              │  ├────────────────────────┤
│ research_entry_id(FK)│  │ id (PK)                │
│ tag_id (FK)          │  │ research_entry_id (FK) │
└──────┬───────────────┘  │ item_type              │
       │                  │ external_item_id       │
       │ N:1              │ source_module          │
       ▼                  │ notes                  │
┌─────────────────┐       │ created_at             │
│ research_tags   │       └────────────────────────┘
├─────────────────┤
│ id (PK)         │
│ name (UNIQUE)   │
└─────────────────┘
```

## 🔐 Authentication & Authorization

```
Request → Check Session → Get User → Check Role → Allow/Deny

Example 1: Create Entry
├─ User logged in? → YES
├─ Role = ADMIN or RESEARCHER? → YES
└─ Allow create

Example 2: Delete Entry
├─ User logged in? → YES
├─ Role = ADMIN? → YES
└─ Allow delete

Example 3: View Entry
├─ User logged in? → YES
├─ Role = ANY → YES
└─ Allow view

Example 4: Anonymous Access
├─ User logged in? → NO
└─ Redirect to login
```

## 📡 API Response Flow

```
Client Request
     ↓
┌────────────────────────┐
│ Flask Route Handler    │
│ - Validate request     │
│ - Check authentication │
│ - Check authorization  │
└──────────┬─────────────┘
           ↓
┌────────────────────────┐
│ Business Logic         │
│ - Process data         │
│ - Database operations  │
│ - Call external APIs   │
└──────────┬─────────────┘
           ↓
┌────────────────────────┐
│ Response Formatting    │
│ - Success: 200/201     │
│   {                    │
│     "data": {...},     │
│     "message": "..."   │
│   }                    │
│                        │
│ - Error: 400/401/403   │
│   {                    │
│     "error": "..."     │
│   }                    │
└──────────┬─────────────┘
           ↓
      JSON Response
```

## 🔄 Data Synchronization

```
Module A (Ordinance)     Research Module     Module B (Resolution)
       │                       │                       │
       │  1. Create Ord #123   │                       │
       ├──────────────────────►│                       │
       │                       │                       │
       │  2. Link Research #1  │                       │
       │     to Ord #123       │                       │
       ├──────────────────────►│                       │
       │                       │                       │
       │                       │  3. Create Res #456   │
       │                       │◄──────────────────────┤
       │                       │                       │
       │                       │  4. Link Research #1  │
       │                       │     to Res #456       │
       │                       │◄──────────────────────┤
       │                       │                       │
       │  5. Query Research    │                       │
       │     for Ord #123      │                       │
       ├──────────────────────►│                       │
       │◄──────────────────────┤                       │
       │  6. Returns Research#1│                       │
       │                       │                       │
       │                       │  7. Query Research    │
       │                       │     for Res #456      │
       │                       │◄──────────────────────┤
       │                       ├──────────────────────►│
       │                       │  8. Returns Research#1│
```

## 🎨 Frontend Component Structure

```
templates/
│
├── base.html
│   ├── Navigation Bar
│   │   ├── Logo
│   │   ├── Menu Items
│   │   └── User Info
│   │
│   ├── Flash Messages
│   └── Footer
│
├── login.html (extends base)
│   └── Login Form
│
├── research_list.html (extends base)
│   ├── Search Bar
│   ├── Filters
│   ├── Entry Cards (dynamic)
│   └── Pagination
│
├── research_detail.html (extends base)
│   ├── Header (Title, Risk, Tags)
│   ├── AI Summary Section
│   ├── Content Sections
│   └── Linked Items Sidebar
│
├── research_form.html (extends base)
│   ├── Basic Info
│   ├── Problem Statement (with AI Assist)
│   ├── Research Details
│   ├── Tags
│   └── Submit Buttons
│
└── analytics.html (extends base)
    ├── Summary Cards
    ├── Chart: By Tag
    ├── Chart: By Risk
    └── Chart: By Year
```

## 🚀 Deployment Architecture

```
┌──────────────────────────────────────────────┐
│          Production Environment               │
├──────────────────────────────────────────────┤
│                                               │
│  ┌────────────────────────────────────────┐  │
│  │        Web Server (Flask)              │  │
│  │  - app.py running on port 5000         │  │
│  │  - Multiple worker processes           │  │
│  └────────────┬───────────────────────────┘  │
│               │                               │
│  ┌────────────▼───────────────────────────┐  │
│  │     Database (SQLite/PostgreSQL)       │  │
│  │  - legislative_research.db             │  │
│  └────────────────────────────────────────┘  │
│                                               │
│  ┌────────────────────────────────────────┐  │
│  │    External Services                   │  │
│  │  - Google Gemini API                   │  │
│  └────────────────────────────────────────┘  │
│                                               │
└──────────────────────────────────────────────┘
```

---

This architecture diagram shows:
1. Clear separation of concerns
2. Request/response flows
3. Database relationships
4. Integration points for other modules
5. Authentication/authorization flow
6. Component structure
