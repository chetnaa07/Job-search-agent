"""Configuration file for API keys and settings"""
import os
from typing import Optional

class Settings:
    """Application settings"""
    
    # Database
    DATABASE_URL: str = "sqlite:///./jobs.db"
    
    # Adzuna API
    ADZUNA_APP_ID: str = os.getenv("ADZUNA_APP_ID", "1509ead9")
    ADZUNA_APP_KEY: str = os.getenv("ADZUNA_APP_KEY", "58f109bb3fa39aff0431b784aa664910")
    ADZUNA_BASE_URL: str = "https://api.adzuna.com/v1/api/jobs"
    
    # Indeed API (uses Indeed Publisher API)
    INDEED_PUBLISHER_ID: str = os.getenv("INDEED_PUBLISHER_ID", "your_indeed_publisher_id")
    INDEED_BASE_URL: str = "http://api.indeed.com/ads/apisearch"
    
    # RapidAPI (for LinkedIn, Naukri alternatives)
    RAPIDAPI_KEY: str = os.getenv("RAPIDAPI_KEY", "your_rapidapi_key")
    
    # JSearch API (via RapidAPI - covers multiple job boards)
    JSEARCH_API_URL: str = "https://jsearch.p.rapidapi.com/search"
    
    # LinkedIn Jobs API (via RapidAPI)
    LINKEDIN_API_URL: str = "https://linkedin-jobs-search.p.rapidapi.com/job"
    
    # Application Settings
    RESULTS_PER_PAGE: int = 50
    MAX_RESULTS: int = 100
    
    # CORS
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]

settings = Settings()
