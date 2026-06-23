"""
Pydantic models used for structured lead scoring output.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class LeadPersonalInfo(BaseModel):
    """
    Personal details about a lead.
    """

    name: str = Field(..., description="Lead full name")

    job_title: str = Field(..., description="Lead job title")

    role_relevance: int = Field(
        ...,
        ge=0,
        le=10,
        description="Role relevance score"
    )

    professional_background: Optional[str] = Field(
        None,
        description="Professional background"
    )


class CompanyInfo(BaseModel):
    """
    Company information.
    """

    company_name: str

    industry: str

    company_size: int

    revenue: Optional[float] = None

    market_presence: int = Field(
        ...,
        ge=0,
        le=10
    )


class LeadScore(BaseModel):
    """
    Lead score information.
    """

    score: int = Field(
        ...,
        ge=0,
        le=100
    )

    scoring_criteria: List[str]

    validation_notes: Optional[str] = None


class LeadScoringResult(BaseModel):
    """
    Final output returned by lead scoring crew.
    """

    personal_info: LeadPersonalInfo

    company_info: CompanyInfo

    lead_score: LeadScore