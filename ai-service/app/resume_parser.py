"""Resume Parser - Extracts structured data from resume files"""

import io
import re
from datetime import datetime
from typing import Dict, Any, List
import PyPDF2
import docx
import spacy
from app.models import (
    ParsedResumeData,
    ContactInfo,
    Skill,
    Experience,
    Education,
    Certification,
    ResumeParseResponse,
)
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class ResumeParser:
    """Parse resumes and extract structured information"""

    def __init__(self):
        # Load spaCy model
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except Exception as e:
            logger.warning(f"Failed to load spaCy model: {e}")
            self.nlp = None

        # Common skill keywords (expandable)
        self.tech_skills = {
            "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go",
            "rust", "kotlin", "swift", "react", "angular", "vue", "node.js", "django",
            "flask", "spring", "express", "fastapi", "sql", "postgresql", "mysql",
            "mongodb", "redis", "docker", "kubernetes", "aws", "azure", "gcp",
            "git", "ci/cd", "agile", "scrum", "machine learning", "deep learning",
            "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
        }

        self.soft_skills = {
            "leadership", "communication", "teamwork", "problem-solving",
            "critical thinking", "creativity", "adaptability", "time management",
            "collaboration", "mentoring", "project management",
        }

    async def parse(self, content: bytes, filename: str, content_type: str) -> ResumeParseResponse:
        """Parse resume file and extract structured data"""
        try:
            # Extract text from file
            raw_text = self._extract_text(content, content_type)

            # Parse structured data
            parsed_data = self._parse_resume_text(raw_text)

            # Analyze resume
            analysis = self._analyze_resume(parsed_data)

            return ResumeParseResponse(
                success=True,
                raw_text=raw_text,
                parsed_data=parsed_data,
                analysis=analysis,
                parsing_status="completed",
                parsed_at=datetime.utcnow(),
            )

        except Exception as e:
            logger.error(f"Resume parsing error: {str(e)}")
            raise

    def _extract_text(self, content: bytes, content_type: str) -> str:
        """Extract text from PDF, DOCX, or TXT file"""
        try:
            if "pdf" in content_type:
                return self._extract_pdf_text(content)
            elif "wordprocessingml" in content_type or "docx" in content_type:
                return self._extract_docx_text(content)
            elif "text" in content_type:
                return content.decode("utf-8")
            else:
                raise ValueError(f"Unsupported file type: {content_type}")
        except Exception as e:
            logger.error(f"Text extraction error: {str(e)}")
            raise

    def _extract_pdf_text(self, content: bytes) -> str:
        """Extract text from PDF"""
        pdf_file = io.BytesIO(content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text

    def _extract_docx_text(self, content: bytes) -> str:
        """Extract text from DOCX"""
        doc_file = io.BytesIO(content)
        doc = docx.Document(doc_file)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text

    def _parse_resume_text(self, text: str) -> ParsedResumeData:
        """Parse resume text and extract structured data"""
        return ParsedResumeData(
            contact_info=self._extract_contact_info(text),
            summary=self._extract_summary(text),
            skills=self._extract_skills(text),
            experience=self._extract_experience(text),
            education=self._extract_education(text),
            certifications=self._extract_certifications(text),
            projects=self._extract_projects(text),
            languages=self._extract_languages(text),
        )

    def _extract_contact_info(self, text: str) -> ContactInfo:
        """Extract contact information"""
        # Email regex
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)

        # Phone regex
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phones = re.findall(phone_pattern, text)

        # LinkedIn
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin = re.search(linkedin_pattern, text, re.IGNORECASE)

        # GitHub
        github_pattern = r'github\.com/[\w-]+'
        github = re.search(github_pattern, text, re.IGNORECASE)

        return ContactInfo(
            email=emails[0] if emails else None,
            phone=phones[0] if phones else None,
            linkedin=linkedin.group(0) if linkedin else None,
            github=github.group(0) if github else None,
        )

    def _extract_summary(self, text: str) -> str:
        """Extract professional summary"""
        # Look for summary section
        summary_keywords = ["summary", "objective", "profile", "about"]
        lines = text.split("\n")

        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in summary_keywords):
                # Extract next few lines as summary
                summary_lines = []
                for j in range(i + 1, min(i + 5, len(lines))):
                    if lines[j].strip() and not self._is_section_header(lines[j]):
                        summary_lines.append(lines[j].strip())
                return " ".join(summary_lines)

        return None

    def _extract_skills(self, text: str) -> List[Skill]:
        """Extract skills from resume"""
        text_lower = text.lower()
        skills = []

        # Extract tech skills
        for skill in self.tech_skills:
            if skill in text_lower:
                skills.append(Skill(
                    name=skill.title(),
                    category="technical",
                ))

        # Extract soft skills
        for skill in self.soft_skills:
            if skill in text_lower:
                skills.append(Skill(
                    name=skill.title(),
                    category="soft",
                ))

        return skills

    def _extract_experience(self, text: str) -> List[Experience]:
        """Extract work experience"""
        # This is a simplified version - in production, use more sophisticated NLP
        experience_list = []
        lines = text.split("\n")

        in_experience_section = False
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in ["experience", "employment", "work history"]):
                in_experience_section = True
                continue

            if in_experience_section and self._is_section_header(line):
                break

        return experience_list

    def _extract_education(self, text: str) -> List[Education]:
        """Extract education information"""
        education_list = []

        # Common degrees
        degrees = ["bachelor", "master", "phd", "doctorate", "mba", "b.s.", "m.s.", "b.a.", "m.a."]
        lines = text.split("\n")

        for line in lines:
            line_lower = line.lower()
            if any(degree in line_lower for degree in degrees):
                # Extract education entry
                education_list.append(Education(
                    institution="",
                    degree=line.strip(),
                    field="",
                ))

        return education_list

    def _extract_certifications(self, text: str) -> List[Certification]:
        """Extract certifications"""
        certifications = []
        # Simplified extraction - look for certification keywords
        cert_keywords = ["certified", "certification", "certificate"]
        lines = text.split("\n")

        for line in lines:
            if any(keyword in line.lower() for keyword in cert_keywords):
                certifications.append(Certification(
                    name=line.strip(),
                    issuer="",
                    date_obtained="",
                ))

        return certifications

    def _extract_projects(self, text: str) -> List[Dict[str, Any]]:
        """Extract projects"""
        return []

    def _extract_languages(self, text: str) -> List[Dict[str, str]]:
        """Extract language proficiencies"""
        return []

    def _is_section_header(self, line: str) -> bool:
        """Check if line is a section header"""
        headers = [
            "experience", "education", "skills", "certifications", "projects",
            "awards", "publications", "languages", "references"
        ]
        return any(header in line.lower() for header in headers)

    def _analyze_resume(self, parsed_data: ParsedResumeData) -> Dict[str, Any]:
        """Analyze parsed resume data"""
        analysis = {
            "total_years_of_experience": self._calculate_years_of_experience(parsed_data.experience),
            "technical_skills_count": len([s for s in parsed_data.skills if s.category == "technical"]),
            "soft_skills_count": len([s for s in parsed_data.skills if s.category == "soft"]),
            "education_level": self._determine_education_level(parsed_data.education),
            "has_certifications": len(parsed_data.certifications) > 0,
        }

        return analysis

    def _calculate_years_of_experience(self, experiences: List[Experience]) -> int:
        """Calculate total years of experience"""
        # Simplified calculation
        return len(experiences)

    def _determine_education_level(self, education: List[Education]) -> str:
        """Determine highest education level"""
        if not education:
            return "unknown"

        education_text = " ".join([e.degree.lower() for e in education])

        if "phd" in education_text or "doctorate" in education_text:
            return "phd"
        elif "master" in education_text or "mba" in education_text:
            return "masters"
        elif "bachelor" in education_text:
            return "bachelors"
        else:
            return "other"
