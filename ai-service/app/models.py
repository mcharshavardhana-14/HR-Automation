"""Pydantic models for AI Service"""

from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime


class ContactInfo(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None


class Skill(BaseModel):
    name: str
    category: Optional[str] = None
    years_of_experience: Optional[int] = None
    proficiency_level: Optional[str] = None


class Experience(BaseModel):
    company: str
    position: str
    start_date: str
    end_date: Optional[str] = None
    current: bool = False
    location: Optional[str] = None
    description: str
    achievements: List[str] = []
    technologies: List[str] = []


class Education(BaseModel):
    institution: str
    degree: str
    field: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    gpa: Optional[float] = None
    location: Optional[str] = None


class Certification(BaseModel):
    name: str
    issuer: str
    date_obtained: str
    expiry_date: Optional[str] = None
    credential_id: Optional[str] = None


class ParsedResumeData(BaseModel):
    contact_info: Optional[ContactInfo] = None
    summary: Optional[str] = None
    skills: List[Skill] = []
    experience: List[Experience] = []
    education: List[Education] = []
    certifications: List[Certification] = []
    projects: List[Dict[str, Any]] = []
    languages: List[Dict[str, str]] = []
    awards: List[Dict[str, Any]] = []
    publications: List[Dict[str, Any]] = []


class ResumeParseResponse(BaseModel):
    success: bool
    raw_text: str
    parsed_data: ParsedResumeData
    analysis: Dict[str, Any]
    parsing_status: str
    parsed_at: datetime


class JobRequirement(BaseModel):
    required_skills: List[Dict[str, Any]]
    nice_to_have_skills: List[Dict[str, Any]] = []
    years_of_experience_min: Optional[int] = None
    years_of_experience_max: Optional[int] = None
    education_requirements: List[Dict[str, Any]] = []
    job_description: str
    job_title: str


class ScreeningRequest(BaseModel):
    job_id: str
    candidate_id: str
    application_id: str
    resume_data: ParsedResumeData
    job_requirements: JobRequirement
    scoring_weights: Optional[Dict[str, float]] = None


class ScoreBreakdown(BaseModel):
    score: float
    details: Dict[str, Any]


class RedFlag(BaseModel):
    type: str
    severity: str
    description: str


class ScreeningResponse(BaseModel):
    overall_score: float
    recommendation: str
    confidence_level: float
    breakdown: Dict[str, ScoreBreakdown]
    red_flags: List[RedFlag] = []
    strengths: List[str] = []
    weaknesses: List[str] = []
    suggested_questions: List[str] = []
    screened_at: datetime


class SkillExtractionRequest(BaseModel):
    text: str
    context: Optional[str] = None


class SkillExtractionResponse(BaseModel):
    skills: List[Skill]
    categories: Dict[str, List[str]]
    total_count: int
