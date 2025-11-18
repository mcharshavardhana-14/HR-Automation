"""Skill Extractor - Extract and categorize skills from text"""

import re
from typing import List, Dict
from app.models import Skill, SkillExtractionResponse
import logging

logger = logging.getLogger(__name__)


class SkillExtractor:
    """Extract skills from text using NLP and pattern matching"""

    def __init__(self):
        # Comprehensive skill database (expandable)
        self.skill_database = {
            "programming_languages": [
                "python", "java", "javascript", "typescript", "c++", "c#", "ruby",
                "go", "rust", "kotlin", "swift", "php", "scala", "r", "matlab",
                "perl", "shell", "bash", "powershell",
            ],
            "web_frameworks": [
                "react", "angular", "vue", "svelte", "next.js", "nuxt",
                "django", "flask", "fastapi", "spring", "express", "nest.js",
                "ruby on rails", "laravel", "asp.net",
            ],
            "databases": [
                "postgresql", "mysql", "mongodb", "redis", "elasticsearch",
                "cassandra", "dynamodb", "oracle", "sql server", "sqlite",
                "neo4j", "couchdb",
            ],
            "cloud_platforms": [
                "aws", "azure", "gcp", "google cloud", "heroku", "digitalocean",
                "ibm cloud", "oracle cloud",
            ],
            "devops": [
                "docker", "kubernetes", "jenkins", "gitlab ci", "github actions",
                "terraform", "ansible", "chef", "puppet", "ci/cd", "git",
                "travis ci", "circleci",
            ],
            "ml_ai": [
                "machine learning", "deep learning", "nlp", "computer vision",
                "tensorflow", "pytorch", "keras", "scikit-learn", "pandas",
                "numpy", "opencv", "hugging face", "llm",
            ],
            "data_tools": [
                "apache spark", "hadoop", "kafka", "airflow", "tableau",
                "power bi", "looker", "sql", "etl", "data warehousing",
            ],
            "methodologies": [
                "agile", "scrum", "kanban", "waterfall", "devops", "tdd",
                "test-driven development", "continuous integration",
                "continuous deployment",
            ],
            "soft_skills": [
                "leadership", "communication", "teamwork", "problem-solving",
                "critical thinking", "creativity", "adaptability", "time management",
                "collaboration", "mentoring", "project management", "strategic thinking",
                "decision making", "conflict resolution", "presentation",
            ],
            "design": [
                "ui/ux", "figma", "sketch", "adobe xd", "photoshop", "illustrator",
                "responsive design", "wireframing", "prototyping",
            ],
            "mobile": [
                "ios", "android", "react native", "flutter", "xamarin", "ionic",
                "swift", "kotlin", "objective-c",
            ],
            "testing": [
                "unit testing", "integration testing", "e2e testing", "jest",
                "pytest", "selenium", "cypress", "junit", "testng",
            ],
        }

    async def extract(self, text: str) -> SkillExtractionResponse:
        """Extract skills from text"""
        try:
            text_lower = text.lower()
            extracted_skills = []
            skills_by_category = {}

            # Extract skills from each category
            for category, skills in self.skill_database.items():
                category_skills = []

                for skill in skills:
                    # Use word boundaries to avoid partial matches
                    pattern = r'\b' + re.escape(skill) + r'\b'
                    if re.search(pattern, text_lower):
                        extracted_skills.append(Skill(
                            name=skill.title() if skill.islower() else skill,
                            category=category,
                        ))
                        category_skills.append(skill)

                if category_skills:
                    skills_by_category[category] = category_skills

            return SkillExtractionResponse(
                skills=extracted_skills,
                categories=skills_by_category,
                total_count=len(extracted_skills),
            )

        except Exception as e:
            logger.error(f"Skill extraction error: {str(e)}")
            raise
