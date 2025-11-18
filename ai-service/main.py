"""
AI Service for HR Automation Platform
Handles resume parsing, candidate screening, and AI-powered analysis
"""

from fastapi import FastAPI, HTTPException, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import uvicorn
from datetime import datetime
import logging

# Import modules
from app.config import settings
from app.resume_parser import ResumeParser
from app.screening_engine import ScreeningEngine
from app.skill_extractor import SkillExtractor
from app.red_flag_detector import RedFlagDetector
from app.models import (
    ResumeParseResponse,
    ScreeningRequest,
    ScreeningResponse,
    SkillExtractionRequest,
    SkillExtractionResponse,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="HR Automation AI Service",
    description="AI-powered resume parsing, screening, and candidate analysis",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
resume_parser = ResumeParser()
screening_engine = ScreeningEngine()
skill_extractor = SkillExtractor()
red_flag_detector = RedFlagDetector()


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "HR Automation AI Service",
        "status": "operational",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "services": {
            "resume_parser": "operational",
            "screening_engine": "operational",
            "skill_extractor": "operational",
            "red_flag_detector": "operational",
        },
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.post("/parse-resume", response_model=ResumeParseResponse)
async def parse_resume(file: UploadFile = File(...)):
    """
    Parse a resume file (PDF, DOCX, TXT) and extract structured data

    Args:
        file: Resume file to parse

    Returns:
        Parsed resume data with extracted information
    """
    try:
        logger.info(f"Parsing resume: {file.filename}")

        # Read file content
        content = await file.read()

        # Parse resume
        result = await resume_parser.parse(
            content=content,
            filename=file.filename,
            content_type=file.content_type,
        )

        logger.info(f"Successfully parsed resume: {file.filename}")
        return result

    except Exception as e:
        logger.error(f"Error parsing resume: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Resume parsing failed: {str(e)}")


@app.post("/screen-candidate", response_model=ScreeningResponse)
async def screen_candidate(request: ScreeningRequest):
    """
    Screen a candidate against job requirements using AI

    Args:
        request: Screening request with candidate data and job requirements

    Returns:
        AI screening results with scores and recommendations
    """
    try:
        logger.info(f"Screening candidate for job: {request.job_id}")

        # Perform AI screening
        result = await screening_engine.screen(request)

        logger.info(f"Screening completed with score: {result.overall_score}")
        return result

    except Exception as e:
        logger.error(f"Error screening candidate: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Candidate screening failed: {str(e)}")


@app.post("/extract-skills", response_model=SkillExtractionResponse)
async def extract_skills(request: SkillExtractionRequest):
    """
    Extract skills from text (resume, job description, etc.)

    Args:
        request: Text to extract skills from

    Returns:
        Extracted skills with categorization
    """
    try:
        logger.info("Extracting skills from text")

        result = await skill_extractor.extract(request.text)

        logger.info(f"Extracted {len(result.skills)} skills")
        return result

    except Exception as e:
        logger.error(f"Error extracting skills: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Skill extraction failed: {str(e)}")


@app.post("/detect-red-flags")
async def detect_red_flags(resume_data: Dict[str, Any]):
    """
    Detect potential red flags in candidate data

    Args:
        resume_data: Parsed resume data

    Returns:
        Detected red flags with severity levels
    """
    try:
        logger.info("Detecting red flags")

        result = await red_flag_detector.detect(resume_data)

        logger.info(f"Detected {len(result.get('red_flags', []))} red flags")
        return result

    except Exception as e:
        logger.error(f"Error detecting red flags: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Red flag detection failed: {str(e)}")


@app.post("/analyze-job-description")
async def analyze_job_description(job_description: str):
    """
    Analyze a job description and extract key requirements

    Args:
        job_description: Job description text

    Returns:
        Analyzed requirements and key criteria
    """
    try:
        logger.info("Analyzing job description")

        result = await screening_engine.analyze_job_description(job_description)

        return result

    except Exception as e:
        logger.error(f"Error analyzing job description: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Job analysis failed: {str(e)}")


@app.post("/generate-interview-questions")
async def generate_interview_questions(
    job_title: str,
    job_description: str,
    candidate_background: Optional[str] = None,
    question_count: int = 10,
):
    """
    Generate AI-powered interview questions based on job and candidate

    Args:
        job_title: Job title
        job_description: Job description
        candidate_background: Optional candidate background for personalization
        question_count: Number of questions to generate

    Returns:
        List of interview questions
    """
    try:
        logger.info(f"Generating {question_count} interview questions for {job_title}")

        result = await screening_engine.generate_interview_questions(
            job_title=job_title,
            job_description=job_description,
            candidate_background=candidate_background,
            question_count=question_count,
        )

        return result

    except Exception as e:
        logger.error(f"Error generating interview questions: {str(e)}")
        raise HTTPException(
            status_code=500, detail=f"Question generation failed: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.ENVIRONMENT == "development",
    )
