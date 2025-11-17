# 🚀 Quick Reference Card

## Installation & Setup

```powershell
# Quick Setup
.\start.ps1

# Or Manual Setup
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your GOOGLE_API_KEY
python app.py
```

## Access URLs

- **Main App:** http://localhost:5000
- **Login:** http://localhost:5000/auth/login
- **Research List:** http://localhost:5000/research
- **Analytics:** http://localhost:5000/analytics
- **API Base:** http://localhost:5000/api

## Demo Accounts

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@lgu.gov.ph | admin123 |
| Researcher | researcher@lgu.gov.ph | researcher123 |
| Councilor | councilor@lgu.gov.ph | councilor123 |
| Viewer | viewer@lgu.gov.ph | viewer123 |

## Quick Commands

```powershell
# Run with demo data
python init_demo_data.py
python app.py

# Just run
.\run.ps1

# Reset database
Remove-Item legislative_research.db
python app.py
```

## API Quick Reference

### Get Research Entries
```http
GET /api/research-entries?search=keyword&tag=health&risk_level=HIGH
```

### Create Research Entry
```http
POST /api/research-entries
Content-Type: application/json

{
  "title": "Research Title",
  "summary": "Summary text",
  "risk_level": "MEDIUM",
  "tags": ["health", "education"]
}
```

### Link to External Item
```http
POST /api/research-entries/{id}/link
Content-Type: application/json

{
  "item_type": "ORDINANCE",
  "external_item_id": "123",
  "source_module": "ORD_TRACKING"
}
```

### Get by Ordinance
```http
GET /api/research-entries/by-ordinance/{ordinance_id}
```

### Analytics
```http
GET /api/analytics/research-by-tag
GET /api/analytics/research-by-risk-level
GET /api/analytics/research-by-year
```

### AI Features
```http
POST /api/ai/summarize-research
POST /api/ai/suggest-legal-basis
POST /api/ai/draft-problem-statement
```

## File Structure

```
Legislative-Analysis-Research/
├── app.py              # Main app
├── models.py           # Database models
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── .env                # Environment vars
├── routes/             # Blueprints
│   ├── auth.py
│   ├── api.py
│   ├── ai_routes.py
│   └── research.py
├── services/           # Business logic
│   └── ai_service.py
└── templates/          # HTML files
    ├── login.html
    ├── register.html
    ├── research_list.html
    ├── research_detail.html
    ├── research_form.html
    └── analytics.html
```

## Environment Variables

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URI=sqlite:///legislative_research.db
GOOGLE_API_KEY=your-api-key
```

## Common Issues

### Import Errors
```powershell
# Activate venv first
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Port Already in Use
```python
# In app.py, change:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### AI Not Working
```
1. Get API key from: https://makersuite.google.com/app/apikey
2. Add to .env: GOOGLE_API_KEY=your-key
3. Restart application
```

## Testing Checklist

- [ ] Can register new user
- [ ] Can login
- [ ] Can create research entry
- [ ] Can search entries
- [ ] Can filter by tag/risk
- [ ] Can view details
- [ ] Can edit entry
- [ ] AI features work
- [ ] Analytics display correctly
- [ ] API endpoints respond

## Integration Example

```javascript
// Get research for your module's item
async function getRelatedResearch(itemType, itemId) {
    const response = await fetch(
        `http://localhost:5000/api/research-entries/by-${itemType.toLowerCase()}/${itemId}`
    );
    return await response.json();
}

// Link research to your item
async function linkResearch(researchId, itemType, itemId) {
    const response = await fetch(
        `http://localhost:5000/api/research-entries/${researchId}/link`,
        {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                item_type: itemType,
                external_item_id: itemId.toString(),
                source_module: 'YOUR_MODULE'
            })
        }
    );
    return await response.json();
}
```

## User Roles & Permissions

| Action | Admin | Researcher | Councilor | Viewer |
|--------|-------|------------|-----------|--------|
| View Entries | ✅ | ✅ | ✅ | ✅ |
| Create Entry | ✅ | ✅ | ❌ | ❌ |
| Edit Own | ✅ | ✅ | ❌ | ❌ |
| Edit Any | ✅ | ❌ | ❌ | ❌ |
| Delete | ✅ | ❌ | ❌ | ❌ |
| Create Tag | ✅ | ✅ | ❌ | ❌ |
| Create Link | ✅ | ✅ | ✅ | ❌ |
| View Analytics | ✅ | ✅ | ✅ | ✅ |
| Use AI | ✅ | ✅ | ✅ | ❌ |

## Support

1. **README.md** - Full documentation
2. **TESTING.md** - Testing guide
3. **API_INTEGRATION.md** - Integration examples
4. **DELIVERABLES.md** - Project summary

## Quick Tips

- Use demo data for quick testing
- Check browser console for JS errors
- Check terminal for Python errors
- All API responses are JSON
- Session cookies used for auth
- Database auto-creates on first run

---

**Need help?** Check README.md for detailed documentation!
