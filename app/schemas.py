from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class JobBase(BaseModel):
    title: str
    company: str
    location: Optional[str] = None
    description: Optional[str] = None
    apply_url: Optional[str] = None
    source: Optional[str] = "Unknown"


class JobResponse(JobBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
