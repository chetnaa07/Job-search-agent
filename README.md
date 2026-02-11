# 🚀 Job Search Agent - AI-Powered Job Aggregator

A full-stack application that aggregates job listings from multiple platforms (Adzuna, Indeed, LinkedIn via JSearch) based on your skills, location, and experience level.

## 📋 Features

- **Multi-Platform Search**: Searches across Adzuna, Indeed, and JSearch (LinkedIn, etc.)
- **Smart Filtering**: Filters jobs by skills and experience level
- **Modern UI**: Beautiful React dashboard with real-time updates
- **Job Management**: Save, view, and delete job listings
- **Statistics Dashboard**: Track total jobs, companies, and search results
- **RESTful API**: FastAPI backend with automatic documentation

## 🏗️ Architecture

```
┌─────────────────┐
│   React Frontend │
│   (Port 5173)    │
└────────┬────────┘
         │ HTTP API
         ▼
┌─────────────────┐
│  FastAPI Backend │
│   (Port 8000)    │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌──────────┐
│ SQLite │ │ Job APIs │
│   DB   │ │ Adzuna   │
└────────┘ │ Indeed   │
           │ JSearch  │
           └──────────┘
```

## 📁 Project Structure

```
job-agent/
├── app/                    # Backend application
│   ├── __init__.py
│   ├── main.py            # FastAPI application
│   ├── models.py          # Database models
│   ├── schemas.py         # Pydantic schemas
│   ├── database.py        # Database configuration
│   ├── job_service.py     # Job API integrations
│   └── config.py          # Configuration settings
├── frontend/              # React application
│   ├── public/
│   ├── src/
│   │   ├── components/    # React components
│   │   │   ├── JobDashboard.jsx
│   │   │   ├── SearchBar.jsx
│   │   │   └── JobCard.jsx
│   │   ├── services/      # API service
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── venv/                  # Python virtual environment
├── requirements.txt       # Python dependencies
└── README.md

```

## 🔧 Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Create and activate virtual environment** (Windows PowerShell):
   ```powershell
   python -m venv venv
   .\\venv\\Scripts\\Activate.ps1
   ```

2. **Install Python dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure API keys** in `app/config.py`:
   - Get Adzuna API keys: https://developer.adzuna.com/
   - Get Indeed Publisher ID: https://www.indeed.com/publisher
   - Get RapidAPI key: https://rapidapi.com/

   Update the following:
   ```python
   ADZUNA_APP_ID = "your_adzuna_app_id"
   ADZUNA_APP_KEY = "your_adzuna_app_key"
   INDEED_PUBLISHER_ID = "your_indeed_publisher_id"
   RAPIDAPI_KEY = "your_rapidapi_key"
   ```

4. **Run the backend server**:
   ```powershell
   uvicorn app.main:app --reload
   ```

   Backend will be available at:
   - API: http://localhost:8000
   - Swagger docs: http://localhost:8000/docs

### Frontend Setup

1. **Navigate to frontend directory**:
   ```powershell
   cd frontend
   ```

2. **Install dependencies** (if not already installed):
   ```powershell
   npm install
   ```

3. **Configure API URL** in `frontend/.env`:
   ```
   VITE_API_URL=http://localhost:8000
   ```

4. **Run the frontend**:
   ```powershell
   npm run dev
   ```

   Frontend will be available at: http://localhost:5173

## 🎯 Usage

1. **Start both servers** (Backend on :8000, Frontend on :5173)

2. **Open browser** to http://localhost:5173

3. **Enter search criteria**:
   - Skills: e.g., "Python", "React", "JavaScript"
   - Location: e.g., "New York", "Remote", "India"
   - Experience: Select from dropdown (Fresher, Junior, Mid-level, Senior)

4. **Click "Search Jobs"** to aggregate results from all platforms

5. **Browse results** and click "Apply Now" to visit the job posting

## 📡 API Endpoints

### Search Jobs
```http
GET /search?skills=python&location=india&experience=junior
```

### Get All Jobs
```http
GET /jobs?skip=0&limit=50
```

### Get Job by ID
```http
GET /jobs/{job_id}
```

### Delete Job
```http
DELETE /jobs/{job_id}
```

### Get Statistics
```http
GET /stats
```

Full API documentation available at: http://localhost:8000/docs

## 🔑 API Keys Required

1. **Adzuna API** (Free tier available)
   - Sign up: https://developer.adzuna.com/

2. **Indeed Publisher API**
   - Sign up: https://www.indeed.com/publisher

3. **RapidAPI** (For JSearch/LinkedIn)
   - Sign up: https://rapidapi.com/
   - Subscribe to JSearch API

## 🛠️ Technologies Used

### Backend
- FastAPI - Modern Python web framework
- SQLAlchemy - SQL toolkit and ORM
- Pydantic - Data validation
- SQLite - Database
- Uvicorn - ASGI server

### Frontend
- React 18 - UI library
- Vite - Build tool
- Axios - HTTP client
- CSS3 - Styling

## 📝 Environment Variables

### Backend (`app/config.py`)
- `ADZUNA_APP_ID`
- `ADZUNA_APP_KEY`
- `INDEED_PUBLISHER_ID`
- `RAPIDAPI_KEY`

### Frontend (`frontend/.env`)
- `VITE_API_URL`

## 🚦 Troubleshooting

**PowerShell Execution Policy Error**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Module Import Errors**:
- Make sure virtual environment is activated
- Check all dependencies are installed

**CORS Errors**:
- Verify backend is running on port 8000
- Check `ALLOWED_ORIGINS` in `app/config.py`

**API Rate Limits**:
- Free tier APIs have rate limits
- Implement caching if needed

## 📈 Future Enhancements

- [ ] User authentication and saved searches
- [ ] Email notifications for new jobs
- [ ] Advanced filtering (salary, job type, etc.)
- [ ] Application tracking system
- [ ] Resume upload and matching
- [ ] Chrome extension
- [ ] Mobile app

## 📄 License

MIT License - feel free to use this project for your own purposes!

## 👨‍💻 Author

Built with ❤️ using FastAPI and React

---

**Happy Job Hunting! 🎯**
