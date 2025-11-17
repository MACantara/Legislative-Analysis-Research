# API Integration Examples for Other Modules

This document provides practical examples for other LGU Legislative Services modules to integrate with the Research and Analysis module.

---

## 🔗 Quick Reference

**Base URL:** `http://localhost:5000`

**Authentication:** Session-based (requires login)

**Content-Type:** `application/json`

---

## Common Integration Scenarios

### Scenario 1: Display Research for an Ordinance

**Use Case:** Ordinance Tracking module wants to show related research on ordinance detail page.

**Implementation:**

```javascript
// JavaScript example for frontend
async function loadResearchForOrdinance(ordinanceId) {
    try {
        const response = await fetch(
            `http://localhost:5000/api/research-entries/by-ordinance/${ordinanceId}`
        );
        const data = await response.json();
        
        if (data.data && data.data.length > 0) {
            displayResearch(data.data);
        } else {
            showNoResearchMessage();
        }
    } catch (error) {
        console.error('Error loading research:', error);
    }
}

function displayResearch(entries) {
    const container = document.getElementById('research-container');
    container.innerHTML = entries.map(entry => `
        <div class="research-card">
            <h4>${entry.title}</h4>
            <p>${entry.summary}</p>
            <span class="risk-badge ${entry.risk_level.toLowerCase()}">
                ${entry.risk_level} Risk
            </span>
            <a href="http://localhost:5000/research/${entry.id}" target="_blank">
                View Full Research
            </a>
        </div>
    `).join('');
}
```

---

### Scenario 2: Link New Resolution to Research

**Use Case:** Resolution module creates a new resolution and wants to link existing research to it.

**Python Example:**

```python
import requests

def link_research_to_resolution(research_id, resolution_id):
    """Link research entry to a resolution"""
    
    url = f"http://localhost:5000/api/research-entries/{research_id}/link"
    
    data = {
        "item_type": "RESOLUTION",
        "external_item_id": str(resolution_id),
        "source_module": "RESOLUTION_TRACKING",
        "notes": "Supporting research for Resolution No. 2025-001"
    }
    
    # Assuming you have a session with authentication
    response = session.post(url, json=data)
    
    if response.status_code == 201:
        print(f"Successfully linked research {research_id} to resolution {resolution_id}")
        return True
    else:
        print(f"Error: {response.json().get('error')}")
        return False
```

**PHP Example:**

```php
<?php
function linkResearchToResolution($researchId, $resolutionId) {
    $url = "http://localhost:5000/api/research-entries/{$researchId}/link";
    
    $data = [
        'item_type' => 'RESOLUTION',
        'external_item_id' => (string)$resolutionId,
        'source_module' => 'RESOLUTION_TRACKING',
        'notes' => 'Supporting research for resolution'
    ];
    
    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Content-Type: application/json'
    ]);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    return $httpCode === 201;
}
?>
```

---

### Scenario 3: Search Research by Topic

**Use Case:** Committee module wants to find all research related to "health" for committee review.

**JavaScript Example:**

```javascript
async function searchResearch(keyword, tag = null) {
    let url = `http://localhost:5000/api/research-entries?search=${encodeURIComponent(keyword)}`;
    
    if (tag) {
        url += `&tag=${encodeURIComponent(tag)}`;
    }
    
    const response = await fetch(url);
    const data = await response.json();
    
    return data.data;
}

// Usage
const healthResearch = await searchResearch('health', 'health');
console.log(`Found ${healthResearch.length} health-related research entries`);
```

---

### Scenario 4: Get Research Statistics for Dashboard

**Use Case:** Main dashboard wants to display research statistics.

**JavaScript Example:**

```javascript
async function getResearchStats() {
    try {
        const [byTag, byRisk, byYear] = await Promise.all([
            fetch('http://localhost:5000/api/analytics/research-by-tag').then(r => r.json()),
            fetch('http://localhost:5000/api/analytics/research-by-risk-level').then(r => r.json()),
            fetch('http://localhost:5000/api/analytics/research-by-year').then(r => r.json())
        ]);
        
        return {
            totalByTag: byTag.data,
            totalByRisk: byRisk.data,
            totalByYear: byYear.data,
            totalEntries: byRisk.data.reduce((sum, item) => sum + item.count, 0)
        };
    } catch (error) {
        console.error('Error loading stats:', error);
        return null;
    }
}

// Usage
const stats = await getResearchStats();
document.getElementById('total-research').textContent = stats.totalEntries;
```

---

### Scenario 5: Create Research from Public Hearing

**Use Case:** Public Hearing module wants to automatically create research entry from hearing results.

**Python Example:**

```python
def create_research_from_hearing(hearing_data):
    """Create research entry based on public hearing"""
    
    url = "http://localhost:5000/api/research-entries"
    
    research_data = {
        "title": f"Research: {hearing_data['topic']}",
        "summary": hearing_data.get('summary', ''),
        "problem_statement": hearing_data.get('issues_raised', ''),
        "objectives": "Document and analyze public hearing outcomes",
        "data_sources": f"Public Hearing ID: {hearing_data['id']}, Participant feedback",
        "impact_assessment": hearing_data.get('recommendations', ''),
        "risk_level": "MEDIUM",
        "tags": hearing_data.get('tags', []),
        "linked_items": [
            {
                "item_type": "HEARING",
                "external_item_id": str(hearing_data['id']),
                "source_module": "HEARING_MGMT"
            }
        ]
    }
    
    response = session.post(url, json=research_data)
    
    if response.status_code == 201:
        entry = response.json()['data']
        print(f"Created research entry ID: {entry['id']}")
        return entry['id']
    else:
        print(f"Error: {response.json().get('error')}")
        return None
```

---

### Scenario 6: Embed Research Widget

**Use Case:** Any module wants to embed a research summary widget.

**HTML/JavaScript Example:**

```html
<!-- Add to your module's page -->
<div id="research-widget"></div>

<script>
async function loadResearchWidget(itemType, itemId) {
    const container = document.getElementById('research-widget');
    
    try {
        const response = await fetch(
            `http://localhost:5000/api/research-entries/by-linked-item?type=${itemType}&id=${itemId}`
        );
        const data = await response.json();
        
        if (data.data && data.data.length > 0) {
            container.innerHTML = `
                <div class="widget research-widget">
                    <h3>
                        <i class="bi bi-journal-text"></i>
                        Related Research (${data.data.length})
                    </h3>
                    <ul>
                        ${data.data.map(entry => `
                            <li>
                                <a href="http://localhost:5000/research/${entry.id}" 
                                   target="_blank">
                                    ${entry.title}
                                </a>
                                <span class="risk-${entry.risk_level.toLowerCase()}">
                                    ${entry.risk_level}
                                </span>
                            </li>
                        `).join('')}
                    </ul>
                </div>
            `;
        } else {
            container.innerHTML = `
                <div class="widget research-widget">
                    <p class="no-data">No related research found</p>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error loading research widget:', error);
        container.innerHTML = '<p class="error">Failed to load research data</p>';
    }
}

// Load widget for ordinance #123
loadResearchWidget('ORDINANCE', '123');
</script>

<style>
.research-widget {
    border: 1px solid #e5e7eb;
    border-radius: 8px;
    padding: 1rem;
    background: #f9fafb;
}

.research-widget h3 {
    margin: 0 0 1rem 0;
    color: #1f2937;
}

.research-widget ul {
    list-style: none;
    padding: 0;
    margin: 0;
}

.research-widget li {
    padding: 0.5rem 0;
    border-bottom: 1px solid #e5e7eb;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.research-widget li:last-child {
    border-bottom: none;
}

.risk-low { color: #059669; }
.risk-medium { color: #d97706; }
.risk-high { color: #dc2626; }
</style>
```

---

## Integration Patterns

### Pattern 1: Polling for Updates

If you need to check for new research entries periodically:

```javascript
// Check every 5 minutes
setInterval(async () => {
    const response = await fetch(
        'http://localhost:5000/api/research-entries?per_page=1'
    );
    const data = await response.json();
    
    if (data.pagination.total_items > lastKnownCount) {
        notifyNewResearch();
        lastKnownCount = data.pagination.total_items;
    }
}, 5 * 60 * 1000);
```

### Pattern 2: Batch Processing

If you need to link multiple items:

```python
def batch_link_research(research_id, items):
    """Link research to multiple legislative items"""
    results = []
    
    for item in items:
        data = {
            "item_type": item['type'],
            "external_item_id": str(item['id']),
            "source_module": item['module']
        }
        
        response = session.post(
            f"http://localhost:5000/api/research-entries/{research_id}/link",
            json=data
        )
        
        results.append({
            'item': item,
            'success': response.status_code == 201
        })
    
    return results
```

### Pattern 3: Error Handling

Always handle errors gracefully:

```javascript
async function safeApiCall(url, options = {}) {
    try {
        const response = await fetch(url, options);
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'API request failed');
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        
        // Show user-friendly message
        showNotification('Unable to load research data. Please try again.', 'error');
        
        // Return fallback data
        return { data: [], error: error.message };
    }
}
```

---

## Authentication Examples

### Using Session Cookies

```javascript
// Login first to establish session
async function loginAndFetchResearch() {
    // Login
    const loginResponse = await fetch('http://localhost:5000/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',  // Important for cookies
        body: JSON.stringify({
            email: 'user@lgu.gov.ph',
            password: 'password123'
        })
    });
    
    if (loginResponse.ok) {
        // Now fetch research (session cookie is sent automatically)
        const response = await fetch('http://localhost:5000/api/research-entries', {
            credentials: 'include'  // Include cookies
        });
        const data = await response.json();
        return data;
    }
}
```

---

## Response Format Reference

### Success Response

```json
{
    "data": {
        "id": 1,
        "title": "Research Title",
        "summary": "Summary text",
        ...
    },
    "message": "Operation successful"
}
```

### Error Response

```json
{
    "error": "Description of what went wrong"
}
```

### List Response

```json
{
    "data": [...],
    "pagination": {
        "page": 1,
        "per_page": 20,
        "total_pages": 5,
        "total_items": 98
    }
}
```

---

## Testing Your Integration

### 1. Test with cURL

```bash
# Get research for ordinance
curl http://localhost:5000/api/research-entries/by-ordinance/123 \
  -H "Cookie: session=your_session_cookie"

# Link research
curl -X POST http://localhost:5000/api/research-entries/1/link \
  -H "Content-Type: application/json" \
  -H "Cookie: session=your_session_cookie" \
  -d '{"item_type":"ORDINANCE","external_item_id":"123","source_module":"YOUR_MODULE"}'
```

### 2. Use Browser Console

```javascript
// Paste in browser console (after logging in)
fetch('/api/research-entries')
  .then(r => r.json())
  .then(data => console.log(data));
```

### 3. Integration Test Script

```python
# test_integration.py
import requests

base_url = "http://localhost:5000"
session = requests.Session()

# Login
session.post(f"{base_url}/auth/login", json={
    "email": "admin@lgu.gov.ph",
    "password": "admin123"
})

# Test linking
response = session.post(
    f"{base_url}/api/research-entries/1/link",
    json={
        "item_type": "ORDINANCE",
        "external_item_id": "999",
        "source_module": "TEST_MODULE"
    }
)

print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test retrieval
response = session.get(f"{base_url}/api/research-entries/by-ordinance/999")
print(f"Found entries: {len(response.json()['data'])}")
```

---

## Best Practices

1. **Always check response status codes**
   - 200: Success
   - 201: Created
   - 400: Bad request (check your data)
   - 401: Not authenticated
   - 403: Not authorized
   - 404: Not found
   - 500: Server error

2. **Handle errors gracefully**
   - Don't crash your module if research API is down
   - Show friendly messages to users
   - Log errors for debugging

3. **Cache when appropriate**
   - Research data doesn't change frequently
   - Cache for 5-10 minutes to reduce load

4. **Use appropriate item types**
   - ORDINANCE
   - RESOLUTION
   - HEARING
   - CONSULTATION
   - COMMITTEE

5. **Include meaningful notes**
   - Help users understand the relationship
   - Add context about why items are linked

---

## Support and Questions

For integration support:
1. Check this document first
2. Review the main README.md
3. Contact the Research module team
4. Check API responses for error messages

---

## Version History

- **v1.0** - Initial API release
- All endpoints stable
- Breaking changes will be announced

---

**Happy Integrating! 🔗**
