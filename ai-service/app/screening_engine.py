"""AI Screening Engine - Scores and ranks candidates"""

import os
from datetime import datetime
from typing import Dict, Any, List
from openai import AsyncOpenAI
from app.models import (
    ScreeningRequest,
    ScreeningResponse,
    ScoreBreakdown,
    RedFlag,
)
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class ScreeningEngine:
    """AI-powered candidate screening and scoring"""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None
        self.default_weights = settings.DEFAULT_SCORE_WEIGHTS

    async def screen(self, request: ScreeningRequest) -> ScreeningResponse:
        """Screen candidate against job requirements"""
        try:
            # Use custom weights if provided, otherwise use defaults
            weights = request.scoring_weights or self.default_weights

            # Calculate individual scores
            skill_match = await self._calculate_skill_match(request)
            experience_relevance = await self._calculate_experience_relevance(request)
            education_fit = await self._calculate_education_fit(request)
            career_trajectory = await self._calculate_career_trajectory(request)
            cultural_alignment = await self._calculate_cultural_alignment(request)
            achievement_impact = await self._calculate_achievement_impact(request)

            # Calculate weighted overall score
            overall_score = (
                skill_match.score * weights["skill_match"] +
                experience_relevance.score * weights["experience_relevance"] +
                education_fit.score * weights["education_fit"] +
                career_trajectory.score * weights["career_trajectory"] +
                cultural_alignment.score * weights["cultural_alignment"] +
                achievement_impact.score * weights["achievement_impact"]
            )

            # Determine recommendation
            recommendation = self._determine_recommendation(overall_score)

            # Generate insights
            strengths, weaknesses = await self._generate_insights(request, overall_score)
            suggested_questions = await self._generate_interview_questions(
                request.job_requirements.job_title,
                request.job_requirements.job_description,
                f"{request.resume_data.summary or ''}",
                5
            )

            return ScreeningResponse(
                overall_score=round(overall_score, 2),
                recommendation=recommendation,
                confidence_level=0.85,  # Can be calculated based on data completeness
                breakdown={
                    "skill_match": skill_match,
                    "experience_relevance": experience_relevance,
                    "education_fit": education_fit,
                    "career_trajectory": career_trajectory,
                    "cultural_alignment": cultural_alignment,
                    "achievement_impact": achievement_impact,
                },
                red_flags=[],  # Will be populated by red flag detector
                strengths=strengths,
                weaknesses=weaknesses,
                suggested_questions=suggested_questions,
                screened_at=datetime.utcnow(),
            )

        except Exception as e:
            logger.error(f"Screening error: {str(e)}")
            raise

    async def _calculate_skill_match(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate skill match score"""
        required_skills = {s["name"].lower() for s in request.job_requirements.required_skills}
        candidate_skills = {s.name.lower() for s in request.resume_data.skills}

        if not required_skills:
            return ScoreBreakdown(score=50.0, details={"message": "No required skills specified"})

        matched_skills = required_skills.intersection(candidate_skills)
        match_percentage = (len(matched_skills) / len(required_skills)) * 100

        return ScoreBreakdown(
            score=min(match_percentage, 100.0),
            details={
                "required_skills": list(required_skills),
                "candidate_skills": list(candidate_skills),
                "matched_skills": list(matched_skills),
                "missing_skills": list(required_skills - candidate_skills),
                "match_percentage": round(match_percentage, 2),
            }
        )

    async def _calculate_experience_relevance(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate experience relevance score"""
        required_years = request.job_requirements.years_of_experience_min or 0
        candidate_experience = request.resume_data.experience

        total_years = len(candidate_experience)  # Simplified

        if total_years >= required_years:
            score = min(85 + (total_years - required_years) * 3, 100)
        else:
            score = max((total_years / required_years) * 70, 0)

        return ScoreBreakdown(
            score=round(score, 2),
            details={
                "required_years": required_years,
                "candidate_years": total_years,
                "meets_requirement": total_years >= required_years,
            }
        )

    async def _calculate_education_fit(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate education fit score"""
        required_education = request.job_requirements.education_requirements
        candidate_education = request.resume_data.education

        if not required_education:
            return ScoreBreakdown(score=75.0, details={"message": "No specific education requirements"})

        # Simplified: Check if candidate has required degree level
        score = 70.0 if candidate_education else 40.0

        return ScoreBreakdown(
            score=score,
            details={
                "required": required_education,
                "candidate": [{"degree": e.degree, "field": e.field} for e in candidate_education],
            }
        )

    async def _calculate_career_trajectory(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate career trajectory score"""
        experience = request.resume_data.experience

        if len(experience) == 0:
            return ScoreBreakdown(score=50.0, details={"message": "No experience data"})

        # Simplified trajectory analysis
        score = 70.0  # Base score
        if len(experience) >= 3:
            score = 85.0

        return ScoreBreakdown(
            score=score,
            details={
                "positions_count": len(experience),
                "progression": "steady",
            }
        )

    async def _calculate_cultural_alignment(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate cultural alignment score"""
        # This would ideally use NLP to analyze language and values
        score = 75.0  # Default neutral score

        return ScoreBreakdown(
            score=score,
            details={"assessment": "neutral"}
        )

    async def _calculate_achievement_impact(self, request: ScreeningRequest) -> ScoreBreakdown:
        """Calculate achievement impact score"""
        experience = request.resume_data.experience
        total_achievements = sum(len(exp.achievements) for exp in experience)

        score = min(60 + (total_achievements * 5), 100)

        return ScoreBreakdown(
            score=score,
            details={
                "achievements_count": total_achievements,
                "has_quantified_achievements": total_achievements > 0,
            }
        )

    def _determine_recommendation(self, score: float) -> str:
        """Determine hiring recommendation based on score"""
        if score >= 90:
            return "strong_proceed"
        elif score >= 75:
            return "proceed"
        elif score >= 60:
            return "review"
        else:
            return "reject"

    async def _generate_insights(self, request: ScreeningRequest, score: float) -> tuple[List[str], List[str]]:
        """Generate strengths and weaknesses"""
        strengths = []
        weaknesses = []

        # Analyze skills
        if len(request.resume_data.skills) > 10:
            strengths.append("Diverse technical skill set")
        elif len(request.resume_data.skills) < 5:
            weaknesses.append("Limited skill set mentioned")

        # Analyze experience
        if len(request.resume_data.experience) >= 3:
            strengths.append("Solid work experience")
        else:
            weaknesses.append("Limited work experience")

        # Analyze education
        if request.resume_data.education:
            strengths.append("Strong educational background")

        return strengths, weaknesses

    async def generate_interview_questions(
        self,
        job_title: str,
        job_description: str,
        candidate_background: str = "",
        question_count: int = 10
    ) -> List[str]:
        """Generate AI-powered interview questions"""
        if not self.client:
            return [
                "Tell me about your experience with the technologies mentioned in the job description.",
                "Describe a challenging project you've worked on.",
                "How do you approach problem-solving?",
                "What interests you about this position?",
                "Where do you see yourself in 5 years?",
            ]

        try:
            prompt = f"""
            Generate {question_count} insightful interview questions for a {job_title} position.

            Job Description:
            {job_description}

            Candidate Background:
            {candidate_background}

            Generate questions that:
            1. Assess technical skills relevant to the role
            2. Evaluate problem-solving abilities
            3. Explore relevant past experience
            4. Determine cultural fit
            5. Are open-ended and thought-provoking

            Return only the questions, numbered 1-{question_count}.
            """

            response = await self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000,
            )

            questions_text = response.choices[0].message.content
            questions = [q.strip() for q in questions_text.split("\n") if q.strip() and q[0].isdigit()]

            return questions[:question_count]

        except Exception as e:
            logger.error(f"Error generating questions: {str(e)}")
            return []

    async def analyze_job_description(self, job_description: str) -> Dict[str, Any]:
        """Analyze job description and extract requirements"""
        # Simplified version - in production, use NLP to extract requirements
        return {
            "key_responsibilities": [],
            "required_skills": [],
            "nice_to_have_skills": [],
            "experience_level": "mid",
        }
