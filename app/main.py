from fastapi import FastAPI, Depends, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from .database import engine, get_db, Base
from .models import Job
from .schemas import JobResponse
from .job_service import aggregate_jobs_from_all_sources
from .config import settings

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Job Agent API",
    version="2.0.0",
    description="AI-powered job search aggregator across multiple platforms"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Job Agent API is running",
        "version": "2.0.0",
        "endpoints": {
            "search": "/search",
            "jobs": "/jobs",
            "job_detail": "/jobs/{id}"
        }
    }


@app.get("/search", response_model=List[JobResponse])
def search_jobs(
    skills: str = Query(..., description="Skills to search for (e.g., 'python', 'react')"),
    location: str = Query(..., description="Job location (e.g., 'New York', 'Remote')"),
    experience: str = Query(..., description="Experience level (e.g., 'junior', 'senior', 'mid-level')"),
    db: Session = Depends(get_db)
):
    """
    Search for jobs from multiple sources (Adzuna, Indeed, JSearch/LinkedIn).
    Aggregates results, filters by skills and experience, and saves to database.
    """
    # Search jobs from all sources
    jobs_data = aggregate_jobs_from_all_sources(skills, location, experience)
    
    # Save jobs to database if not already existing
    for job_data in jobs_data:
        # Check if job already exists
        existing_job = db.query(Job).filter(
            Job.title == job_data["title"],
            Job.company == job_data["company"],
            Job.location == job_data["location"]
        ).first()
        
        if not existing_job:
            # Create new job entry
            new_job = Job(
                title=job_data["title"],
                company=job_data["company"],
                location=job_data["location"],
                description=job_data["description"],
                apply_url=job_data["apply_url"],
                source=job_data.get("source", "Unknown")
            )
            db.add(new_job)
    
    # Commit all new jobs
    db.commit()
    
    # Query jobs from database
    jobs = db.query(Job).filter(
        Job.title.contains(skills) | Job.description.contains(skills)
    ).limit(settings.MAX_RESULTS).all()
    
    return jobs


@app.get("/jobs", response_model=List[JobResponse])
def get_all_jobs(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(50, ge=1, le=100, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """
    Get all saved jobs from database with pagination.
    """
    jobs = db.query(Job).offset(skip).limit(limit).all()
    return jobs


@app.get("/jobs/{job_id}", response_model=JobResponse)
def get_job_by_id(job_id: int, db: Session = Depends(get_db)):
    """
    Get specific job by ID.
    """
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@app.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    """
    Delete a job by ID.
    """
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    db.delete(job)
    db.commit()
    return {"message": f"Job {job_id} deleted successfully"}


@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    """
    Get statistics about saved jobs.
    """
    total_jobs = db.query(Job).count()
    
    # Get top companies
    companies = db.query(Job.company).distinct().all()
    
    return {
        "total_jobs": total_jobs,
        "total_companies": len(companies),
        "companies": [c[0] for c in companies[:10]]
    }
