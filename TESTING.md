# Testing Guide for Legislative Research and Analysis Module

This guide provides comprehensive testing procedures for the Legislative Research and Analysis Module.

---

## 🧪 Table of Contents

1. [Quick Start Testing](#quick-start-testing)
2. [Authentication Testing](#authentication-testing)
3. [Research Entry Testing](#research-entry-testing)
4. [Tag Management Testing](#tag-management-testing)
5. [Search and Filter Testing](#search-and-filter-testing)
6. [AI Features Testing](#ai-features-testing)
7. [Linking Testing](#linking-testing)
8. [Analytics Testing](#analytics-testing)
9. [API Testing](#api-testing)
10. [Integration Testing](#integration-testing)

---

## Quick Start Testing

### Option 1: Using Demo Data

1. Run the quick start script:
   ```powershell
   .\start.ps1
   ```

2. When prompted, choose to create demo data (y)

3. Login with demo accounts:
   - **Admin**: admin@lgu.gov.ph / admin123
   - **Researcher**: researcher@lgu.gov.ph / researcher123
   - **Councilor**: councilor@lgu.gov.ph / councilor123
   - **Viewer**: viewer@lgu.gov.ph / viewer123

### Option 2: Manual Testing

1. Start the application:
   ```powershell
   python app.py
   ```

2. Navigate to: http://localhost:5000

3. Register a new account with ADMIN role

---

## Authentication Testing

### Test Case 1: User Registration

**Steps:**
1. Navigate to http://localhost:5000
2. Click "Register here"
3. Fill in the form:
   - Name: Test User
   - Email: test@example.com
   - Password: password123
   - Role: RESEARCHER
4. Click Register

**Expected Result:**
- Success message appears
- Redirected to login page

**Verification:**
- Can login with the new credentials

### Test Case 2: Login

**Steps:**
1. Navigate to login page
2. Enter valid credentials
3. Check "Remember me"
4. Click Login

**Expected Result:**
- Success message
- Redirected to research list page
- Navigation bar shows user name and role

### Test Case 3: Role-Based Access

**Test with VIEWER role:**
1. Login as viewer@lgu.gov.ph
2. Try to access /research/new

**Expected Result:**
- Access denied or redirected
- No "New Entry" button visible in navigation

**Test with ADMIN role:**
1. Login as admin@lgu.gov.ph
2. All features accessible

---

## Research Entry Testing

### Test Case 4: Create Research Entry

**Steps:**
1. Login as ADMIN or RESEARCHER
2. Click "New Entry" in navigation
3. Fill in all fields:
   - Title: "Test Research Entry"
   - Summary: "This is a test summary"
   - Problem Statement: "Test problem"
   - Objectives: "Test objectives"
   - Legal Basis: "Test legal basis"
   - Data Sources: "Test sources"
   - Impact Assessment: "Test impact"
   - Risk Level: MEDIUM
4. Select at least 2 tags (or create new ones)
5. Click "Create Entry"

**Expected Result:**
- Success message
- Redirected to entry detail page
- All information displayed correctly

### Test Case 5: View Research Entry

**Steps:**
1. From research list, click on any entry
2. Review all sections

**Expected Result:**
- All fields displayed correctly
- Tags shown as badges
- Creator information visible
- Linked items section present
- Edit button visible (if authorized)

### Test Case 6: Edit Research Entry

**Steps:**
1. Open a research entry you created
2. Click "Edit Entry"
3. Modify the title and summary
4. Change risk level
5. Add/remove tags
6. Click "Update Entry"

**Expected Result:**
- Success message
- Changes reflected on detail page
- Updated timestamp changed

### Test Case 7: Delete Research Entry

**Steps:**
1. Login as ADMIN
2. Use API or database to delete an entry
3. Try to view the deleted entry

**Expected Result:**
- Entry marked as deleted in database
- Not shown in list views
- Direct access returns "not found"

---

## Tag Management Testing

### Test Case 8: Create Tag via Form

**Steps:**
1. Go to create/edit research page
2. Scroll to Tags section
3. Type "test-tag" in new tag field
4. Click "Add Tag"

**Expected Result:**
- Tag appears in checkbox list
- Tag is automatically selected
- Tag saved to database

### Test Case 9: Create Tag via API

**Steps:**
1. Use API client or cURL:
   ```powershell
   curl -X POST http://localhost:5000/api/tags `
     -H "Content-Type: application/json" `
     -b cookies.txt `
     -d '{"name":"api-test-tag"}'
   ```

**Expected Result:**
- 201 Created response
- Tag returned in response
- Tag available in forms

---

## Search and Filter Testing

### Test Case 10: Keyword Search

**Steps:**
1. Navigate to research list
2. Enter "health" in search box
3. Click "Apply Filters"

**Expected Result:**
- Only entries with "health" in title, summary, or problem statement shown
- Results update immediately

### Test Case 11: Tag Filter

**Steps:**
1. Select "education" from Tag dropdown
2. Click "Apply Filters"

**Expected Result:**
- Only entries tagged with "education" displayed
- Count matches expectation

### Test Case 12: Risk Level Filter

**Steps:**
1. Select "HIGH" from Risk Level dropdown
2. Click "Apply Filters"

**Expected Result:**
- Only high-risk entries shown
- Risk badges all show HIGH

### Test Case 13: Combined Filters

**Steps:**
1. Enter search keyword: "program"
2. Select tag: "youth"
3. Select risk: "MEDIUM"
4. Click "Apply Filters"

**Expected Result:**
- Results match all criteria
- Empty state shown if no matches

### Test Case 14: Pagination

**Steps:**
1. If more than 10 entries exist
2. Navigate to page 2
3. Click Previous

**Expected Result:**
- Correct entries shown per page
- Pagination controls work smoothly

---

## AI Features Testing

### Test Case 15: Generate AI Summary

**Prerequisites:** GOOGLE_API_KEY must be set in .env

**Steps:**
1. Open any research entry detail page
2. Click "Generate AI Summary"
3. Wait for response

**Expected Result:**
- Button shows loading state
- AI-generated summary appears in green box
- Summary is relevant to the content

### Test Case 16: AI Problem Statement Assist

**Steps:**
1. Go to create research page
2. Click "AI Assist" button near Problem Statement
3. Enter Topic: "Traffic congestion"
4. Enter Context: "Rush hour issues in main street"
5. Click "Generate Problem Statement"

**Expected Result:**
- Loading indicator shows
- Generated problem statement appears
- "Use This" button copies to form field

### Test Case 17: Legal Basis Suggestions

**Steps:**
1. In create/edit form, fill in title and problem statement
2. Click "Suggest" button near Legal Basis
3. Wait for response

**Expected Result:**
- Suggestions appended to Legal Basis field
- Relevant Philippine laws mentioned
- Format is clear and usable

### Test Case 18: AI with Missing API Key

**Steps:**
1. Remove GOOGLE_API_KEY from .env
2. Restart application
3. Try any AI feature

**Expected Result:**
- Error message: "AI service is not configured"
- Graceful degradation
- Rest of app works normally

---

## Linking Testing

### Test Case 19: Link to Ordinance

**Steps:**
1. Open a research entry
2. Use API to create link:
   ```powershell
   curl -X POST http://localhost:5000/api/research-entries/1/link `
     -H "Content-Type: application/json" `
     -b cookies.txt `
     -d '{"item_type":"ORDINANCE","external_item_id":"101","source_module":"ORD_TRACKING"}'
   ```

**Expected Result:**
- Link created successfully
- Shows in detail page sidebar
- Proper icon and color coding

### Test Case 20: Query by Linked Item

**Steps:**
1. Use API:
   ```powershell
   curl http://localhost:5000/api/research-entries/by-ordinance/101 `
     -b cookies.txt
   ```

**Expected Result:**
- Returns all research entries linked to ordinance 101
- Proper JSON structure

### Test Case 21: Multiple Item Types

**Steps:**
1. Link research entry to:
   - ORDINANCE (ID: 101)
   - RESOLUTION (ID: 201)
   - HEARING (ID: 301)
   - COMMITTEE (ID: 401)

**Expected Result:**
- All links appear in sidebar
- Each with correct icon and color
- Query endpoints work for each type

---

## Analytics Testing

### Test Case 22: Dashboard Display

**Steps:**
1. Click "Analytics" in navigation
2. Review all sections

**Expected Result:**
- Summary cards show correct counts
- Charts render properly
- Data matches actual entries

### Test Case 23: Research by Tag Chart

**Expected:**
- Bar chart with all tags
- Bars proportional to counts
- Sorted by count (highest first)

### Test Case 24: Research by Risk Level

**Expected:**
- Three risk levels shown
- Color coding matches (green, yellow, red)
- Percentages add up to 100%

### Test Case 25: Research by Year

**Expected:**
- Bar chart showing trend over years
- Current year included
- Height represents entry count

### Test Case 26: Empty Analytics

**Steps:**
1. With fresh database (no entries)
2. View analytics page

**Expected Result:**
- Zeros in summary cards
- "No data available" messages
- No errors or crashes

---

## API Testing

### Test Case 27: List Entries API

**Request:**
```powershell
curl http://localhost:5000/api/research-entries?page=1&per_page=5 `
  -b cookies.txt
```

**Expected Response:**
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 5,
    "total_pages": ...,
    "total_items": ...
  }
}
```

### Test Case 28: Create Entry API

**Request:**
```powershell
curl -X POST http://localhost:5000/api/research-entries `
  -H "Content-Type: application/json" `
  -b cookies.txt `
  -d '{
    "title":"API Test Entry",
    "summary":"Created via API",
    "risk_level":"LOW",
    "tags":["health"]
  }'
```

**Expected:**
- 201 Created status
- Entry object returned
- Entry appears in list

### Test Case 29: Unauthorized Access

**Request:**
```powershell
curl http://localhost:5000/api/research-entries
# Without cookies
```

**Expected:**
- 401 Unauthorized
- Error message about authentication

### Test Case 30: Invalid Data

**Request:**
```powershell
curl -X POST http://localhost:5000/api/research-entries `
  -H "Content-Type: application/json" `
  -b cookies.txt `
  -d '{"summary":"No title provided"}'
```

**Expected:**
- 400 Bad Request
- Error message about required field

---

## Integration Testing

### Test Case 31: External Module Integration

**Scenario:** Ordinance Tracking module wants to get research

**Steps:**
1. Create research entry with ID 1
2. Link to ordinance 123
3. Ordinance module calls:
   ```
   GET /api/research-entries/by-ordinance/123
   ```

**Expected:**
- Returns research entry #1
- Proper JSON format
- All necessary fields included

### Test Case 32: Multiple Module Links

**Scenario:** Research supports multiple legislative items

**Steps:**
1. Create research entry
2. Link to:
   - Ordinance 100
   - Resolution 200
   - Hearing 300

3. Each module queries their item
4. All get same research entry

**Expected:**
- Consistent data across all queries
- No conflicts

---

## Performance Testing

### Test Case 33: Large Dataset

**Setup:**
1. Create 100+ research entries
2. Add multiple tags to each
3. Create numerous links

**Tests:**
- List page loads in < 2 seconds
- Search responds in < 1 second
- Analytics calculates in < 3 seconds

### Test Case 34: Concurrent Users

**Setup:**
1. Open 5 browser tabs
2. Login as different users
3. Perform operations simultaneously

**Expected:**
- No errors
- No data corruption
- Proper session isolation

---

## Security Testing

### Test Case 35: SQL Injection

**Steps:**
1. Try SQL injection in search:
   ```
   ' OR '1'='1
   ```

**Expected:**
- No SQL error
- Proper escaping
- No unauthorized data access

### Test Case 36: XSS Prevention

**Steps:**
1. Create entry with title:
   ```
   <script>alert('XSS')</script>
   ```

**Expected:**
- Script not executed
- Displayed as text
- Properly escaped in HTML

### Test Case 37: CSRF Protection

**Steps:**
1. Try to submit form from external page
2. Without proper session

**Expected:**
- Request rejected
- No data modification

---

## Error Handling Testing

### Test Case 38: Database Connection Error

**Steps:**
1. Rename database file while app running
2. Try to create entry

**Expected:**
- Graceful error message
- No crash
- Logging of error

### Test Case 39: AI Service Timeout

**Steps:**
1. Simulate slow AI response
2. User waits

**Expected:**
- Loading indicator persists
- Timeout after reasonable time
- Error message if fails

---

## Browser Compatibility

### Test Case 40: Cross-Browser Testing

**Browsers to test:**
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (if available)

**Check:**
- Layout renders correctly
- All features work
- No console errors

---

## Mobile Responsiveness

### Test Case 41: Mobile View

**Steps:**
1. Open in mobile device or browser dev tools
2. Test all pages

**Expected:**
- Responsive design works
- Navigation accessible
- Forms usable on mobile

---

## Automated Testing Examples

### Using Python requests

```python
import requests

# Setup
base_url = "http://localhost:5000"
session = requests.Session()

# Login
login_data = {
    "email": "admin@lgu.gov.ph",
    "password": "admin123"
}
response = session.post(f"{base_url}/auth/login", json=login_data)
assert response.status_code == 200

# Create entry
entry_data = {
    "title": "Automated Test Entry",
    "summary": "Created by automated test",
    "risk_level": "LOW"
}
response = session.post(f"{base_url}/api/research-entries", json=entry_data)
assert response.status_code == 201
entry_id = response.json()["data"]["id"]

# Get entry
response = session.get(f"{base_url}/api/research-entries/{entry_id}")
assert response.status_code == 200
assert response.json()["data"]["title"] == "Automated Test Entry"

print("✓ All automated tests passed!")
```

---

## Regression Testing Checklist

After any code changes, verify:

- [ ] All existing entries still accessible
- [ ] Authentication still works
- [ ] Search functionality intact
- [ ] Analytics still accurate
- [ ] AI features still respond
- [ ] Links still resolve
- [ ] No console errors
- [ ] Database migrations successful

---

## Bug Reporting Template

When you find a bug, report it with:

```
Title: [Brief description]

Steps to Reproduce:
1. ...
2. ...
3. ...

Expected Result:
...

Actual Result:
...

Environment:
- Browser: ...
- User Role: ...
- Date/Time: ...

Screenshots:
[Attach if relevant]
```

---

## Testing Completion Report

After completing all tests, document:

1. **Tests Passed:** X/40
2. **Tests Failed:** X/40
3. **Bugs Found:** List
4. **Critical Issues:** List
5. **Recommendations:** List improvements

---

**Happy Testing! 🧪**

Remember: Good testing leads to reliable software!
