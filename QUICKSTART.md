# Quick Start Guide - Job Search Agent

## 🚀 Quick Setup (5 minutes)

### Step 1: Get API Keys (Required)

1. **Adzuna** (Recommended - Free tier)
   - Visit: https://developer.adzuna.com/
   - Sign up → Get App ID and App Key
   
2. **Indeed** (Optional)
   - Visit: https://www.indeed.com/publisher
   - Sign up → Get Publisher ID
   
3. **RapidAPI** (Optional - For LinkedIn jobs)
   - Visit: https://rapidapi.com/
   - Sign up → Subscribe to JSearch API → Get API Key

### Step 2: Configure Backend

Open `app/config.py` and update:

```python
class Settings:
    ADZUNA_APP_ID: str = "YOUR_ACTUAL_APP_ID"
    ADZUNA_APP_KEY: str = "YOUR_ACTUAL_APP_KEY"
    INDEED_PUBLISHER_ID: str = "YOUR_PUBLISHER_ID"  # Optional
    RAPIDAPI_KEY: str = "YOUR_RAPIDAPI_KEY"  # Optional
```

### Step 3: Run the Application

**Option A: Use the startup script** (Recommended):
```powershell
.\start.ps1
```

**Option B: Manual start**:

Terminal 1 (Backend):
```powershell
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Terminal 2 (Frontend):
```powershell
cd frontend
npm run dev
```

### Step 4: Open Application

Open your browser to:
- **Frontend**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs

## 🎯 How to Use

1. Enter your **skills** (e.g., "Python", "React")
2. Enter **location** (e.g., "New York", "Remote", "India")
3. Select **experience level** from dropdown
4. Click "🚀 Search Jobs"
5. Browse results from multiple job portals!

## 📊 What Gets Searched

- **Adzuna**: Global job board
- **Indeed**: World's largest job site
- **JSearch/RapidAPI**: LinkedIn, ZipRecruiter, and more

## ⚡ Pro Tips

- Use specific skills for better results (e.g., "React Developer" vs just"React")
- Try "Remote" as location for remote jobs
- Results are saved to database for quick access later
- Check `/stats` endpoint to see total jobs found

## 🔧 Troubleshooting

**No jobs found?**
- Check your API keys are correct
- Try broader search terms
- Some APIs have rate limits on free tiers

**Frontend not connecting to backend?**
- Ensure backend is running on port 8000
- Check `frontend/.env` has `VITE_API_URL=http://localhost:8000`

**PowerShell script error?**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📚 API Endpoints You Can Use

```
GET  /                              # API info
GET  /search                        # Search jobs (params: skills, location, experience)
GET  /jobs                          # Get all saved jobs (params: skip, limit)
GET  /jobs/{id}                     # Get specific job
DELETE /jobs/{id}                   # Delete job
GET  /stats                         # Get statistics
GET  /docs                          # Swagger UI
```

## 🎨 Customization Ideas

- Modify `SearchBar.css` to change color scheme
- Add more experience levels in `SearchBar.jsx`
- Customize job card layout in `JobCard.jsx`
- Add filters in dashboard (salary, job type, etc.)

## 📱 Testing API Without Frontend

Use Swagger UI at http://localhost:8000/docs or:

```powershell
# Search jobs
curl "http://localhost:8000/search?skills=python&location=india&experience=junior"

# Get stats
curl "http://localhost:8000/stats"
```

---

**Need Help?** Check [README.md](README.md) for detailed documentation!
