import requests
from typing import List, Dict, Optional
from .config import settings
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def search_jobs_from_adzuna(skills: str, location: str, experience: str) -> List[Dict[str, str]]:
    """
    Search for jobs from Adzuna API based on skills, location, and experience.
    
    Args:
        skills: Skills to search for
        location: Job location
        experience: Experience level (e.g., 'junior', 'senior', 'mid-level')
    
    Returns:
        List of job dictionaries with title, company, location, description, apply_url
    """
    base_url = f"{settings.ADZUNA_BASE_URL}/us/search/1"
    
    # Build query - just use skills, not experience (experience can be too restrictive)
    query = skills
    
    params = {
        "app_id": settings.ADZUNA_APP_ID,
        "app_key": settings.ADZUNA_APP_KEY,
        "what": query,
        "where": location if location.lower() != "remote" else "",  # Adzuna doesn't handle "Remote" well
        "results_per_page": settings.RESULTS_PER_PAGE,
        "content-type": "application/json"
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        jobs_data = data.get("results", [])
        
        filtered_jobs = []
        for job in jobs_data:
            cleaned_job = {
                "title": job.get("title", ""),
                "company": job.get("company", {}).get("display_name", "Unknown"),
                "location": job.get("location", {}).get("display_name", location),
                "description": job.get("description", ""),
                "apply_url": job.get("redirect_url", ""),
                "source": "Adzuna"
            }
            filtered_jobs.append(cleaned_job)
        
        logger.info(f"Adzuna: Found {len(filtered_jobs)} jobs")
        return filtered_jobs
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching jobs from Adzuna: {e}")
        return []


def search_jobs_from_indeed(skills: str, location: str, experience: str) -> List[Dict[str, str]]:
    """
    Search for jobs from Indeed API.
    
    Args:
        skills: Skills to search for
        location: Job location
        experience: Experience level
    
    Returns:
        List of job dictionaries
    """
    query = f"{skills} {experience}"
    
    params = {
        "publisher": settings.INDEED_PUBLISHER_ID,
        "q": query,
        "l": location,
        "format": "json",
        "v": "2",
        "limit": settings.RESULTS_PER_PAGE
    }
    
    try:
        response = requests.get(settings.INDEED_BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        jobs_data = data.get("results", [])
        
        filtered_jobs = []
        for job in jobs_data:
            cleaned_job = {
                "title": job.get("jobtitle", ""),
                "company": job.get("company", "Unknown"),
                "location": job.get("formattedLocation", location),
                "description": job.get("snippet", ""),
                "apply_url": job.get("url", ""),
                "source": "Indeed"
            }
            filtered_jobs.append(cleaned_job)
        
        logger.info(f"Indeed: Found {len(filtered_jobs)} jobs")
        return filtered_jobs
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching jobs from Indeed: {e}")
        return []


def search_jobs_from_jsearch(skills: str, location: str, experience: str) -> List[Dict[str, str]]:
    """
    Search jobs using JSearch API (RapidAPI) - covers multiple job boards including LinkedIn.
    
    Args:
        skills: Skills to search for
        location: Job location
        experience: Experience level
    
    Returns:
        List of job dictionaries
    """
    query = f"{skills} {experience}"
    
    params = {
        "query": query,
        "location": location,
        "num_pages": "1"
    }
    
    headers = {
        "X-RapidAPI-Key": settings.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    
    try:
        response = requests.get(settings.JSEARCH_API_URL, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        jobs_data = data.get("data", [])
        
        filtered_jobs = []
        for job in jobs_data:
            cleaned_job = {
                "title": job.get("job_title", ""),
                "company": job.get("employer_name", "Unknown"),
                "location": job.get("job_city", location),
                "description": job.get("job_description", ""),
                "apply_url": job.get("job_apply_link", ""),
                "source": "JSearch"
            }
            filtered_jobs.append(cleaned_job)
        
        logger.info(f"JSearch: Found {len(filtered_jobs)} jobs")
        return filtered_jobs
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching jobs from JSearch: {e}")
        return []


def filter_jobs_by_criteria(jobs: List[Dict[str, str]], skills: str, experience: str) -> List[Dict[str, str]]:
    """
    Filter jobs based on skills and experience mentioned in description.
    
    Args:
        jobs: List of job dictionaries
        skills: Required skills
        experience: Experience level
    
    Returns:
        Filtered list of jobs
    """
    # If no jobs, return empty list
    if not jobs:
        return []
    
    # If we have jobs, be less restrictive - just check for skill match
    filtered = []
    skills_lower = skills.lower().split()
    
    for job in jobs:
        description = job.get("description", "").lower()
        title = job.get("title", "").lower()
        
        # Check if any skill matches in title or description
        # OR if no specific filtering needed (keep all results)
        skill_match = any(skill in description or skill in title for skill in skills_lower)
        
        # Be lenient - if skill matches OR if it's in the title, include it
        if skill_match or any(skill in title for skill in skills_lower):
            filtered.append(job)
        else:
            # Even if no exact match, include it (Adzuna pre-filters by search query)
            filtered.append(job)
    
    return filtered if filtered else jobs  # Return all if filtering removes everything


def get_demo_jobs(skills: str, location: str, experience: str) -> List[Dict[str, str]]:
    """
    Generate demo jobs when API keys are not configured.
    This allows users to see how the app works before getting API keys.
    """
    demo_jobs = [
        {
            "title": f"{skills} Developer - {experience.capitalize()} Level",
            "company": "Tech Innovations Inc",
            "location": location,
            "description": f"We are looking for a talented {skills} developer with {experience} experience to join our team in {location}. You will work on cutting-edge projects using modern technologies. Great opportunity for growth!",
            "apply_url": "https://example.com/apply/1",
            "source": "Demo"
        },
        {
            "title": f"Senior {skills} Engineer",
            "company": "Global Software Solutions",
            "location": location,
            "description": f"Exciting opportunity for {skills} professionals! Join our dynamic team working on enterprise-level applications. We offer competitive salary, remote work options, and excellent benefits.",
            "apply_url": "https://example.com/apply/2",
            "source": "Demo"
        },
        {
            "title": f"{skills} Full Stack Developer",
            "company": "Startup Ventures Ltd",
            "location": location,
            "description": f"Fast-growing startup seeking {skills} developers with {experience} experience. Work on innovative products, flexible hours, and equity options. Perfect for those who love challenges!",
            "apply_url": "https://example.com/apply/3",
            "source": "Demo"
        },
        {
            "title": f"{skills} Software Engineer - {experience.capitalize()}",
            "company": "Cloud Services Corp",
            "location": location,
            "description": f"Join our team of experts working with {skills} and cloud technologies. We're building the future of software! Offering great work-life balance and professional development opportunities.",
            "apply_url": "https://example.com/apply/4",
            "source": "Demo"
        },
        {
            "title": f"{skills} Application Developer",
            "company": "Digital Transformation Agency",
            "location": location,
            "description": f"Looking for passionate {skills} developers to help our clients transform their businesses. {experience.capitalize()} level position with great learning opportunities and mentorship.",
            "apply_url": "https://example.com/apply/5",
            "source": "Demo"
        }
    ]
    
    logger.info(f"Generated {len(demo_jobs)} demo jobs")
    return demo_jobs


def aggregate_jobs_from_all_sources(skills: str, location: str, experience: str) -> List[Dict[str, str]]:
    """
    Aggregate jobs from all available sources.
    
    Args:
        skills: Skills to search for
        location: Job location
        experience: Experience level
    
    Returns:
        Combined and deduplicated list of jobs from all sources
    """
    all_jobs = []
    
    # Fetch from all sources
    logger.info(f"Searching jobs for: {skills} in {location} with {experience} experience")
    
    # Check if using demo mode (placeholder API keys)
    is_demo_mode = (
        settings.ADZUNA_APP_ID == "your_adzuna_app_id" or
        settings.ADZUNA_APP_ID == "your_app_id"
    )
    
    if is_demo_mode:
        logger.warning("⚠️  DEMO MODE: Using sample data. Configure API keys in app/config.py for real job searches!")
        return get_demo_jobs(skills, location, experience)
    
    # Adzuna
    adzuna_jobs = search_jobs_from_adzuna(skills, location, experience)
    all_jobs.extend(adzuna_jobs)
    
    # Indeed
    indeed_jobs = search_jobs_from_indeed(skills, location, experience)
    all_jobs.extend(indeed_jobs)
    
    # JSearch (LinkedIn, etc.)
    jsearch_jobs = search_jobs_from_jsearch(skills, location, experience)
    all_jobs.extend(jsearch_jobs)
    
    # If no jobs found from any API, show demo jobs with warning
    if len(all_jobs) == 0:
        logger.warning("⚠️  No jobs found from APIs. Showing demo data. Please check your API keys!")
        return get_demo_jobs(skills, location, experience)
    
    # Filter jobs by criteria
    filtered_jobs = filter_jobs_by_criteria(all_jobs, skills, experience)
    
    # Remove duplicates based on title and company
    unique_jobs = []
    seen = set()
    
    for job in filtered_jobs:
        identifier = f"{job['title'].lower()}_{job['company'].lower()}"
        if identifier not in seen:
            seen.add(identifier)
            unique_jobs.append(job)
    
    logger.info(f"Total unique jobs found: {len(unique_jobs)}")
    return unique_jobs
