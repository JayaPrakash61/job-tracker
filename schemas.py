from datetime import date
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ApplicationStatus(str, Enum):
    saved = "Saved"
    applied = "Applied"
    interview = "Interview"
    offer = "Offer"
    rejected = "Rejected"


class JobApplication(BaseModel):
    company: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)
    link: Optional[str] = None
    status: ApplicationStatus = ApplicationStatus.saved
    date_applied: Optional[date] = None
    notes: Optional[str] = None
class JobApplicationOut(JobApplication):
    id: int