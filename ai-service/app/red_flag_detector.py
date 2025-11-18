"""Red Flag Detector - Identify potential concerns in candidate profiles"""

from typing import Dict, Any, List
from datetime import datetime
from dateutil import parser as date_parser
import logging

logger = logging.getLogger(__name__)


class RedFlagDetector:
    """Detect potential red flags in candidate data"""

    async def detect(self, resume_data: Dict[str, Any]) -> Dict[str, Any]:
        """Detect red flags in resume data"""
        try:
            red_flags = []

            # Check for employment gaps
            gap_flags = self._detect_employment_gaps(resume_data.get("experience", []))
            red_flags.extend(gap_flags)

            # Check for job hopping
            hopping_flags = self._detect_job_hopping(resume_data.get("experience", []))
            red_flags.extend(hopping_flags)

            # Check for inconsistencies
            inconsistency_flags = self._detect_inconsistencies(resume_data)
            red_flags.extend(inconsistency_flags)

            # Check for missing critical information
            missing_info_flags = self._detect_missing_information(resume_data)
            red_flags.extend(missing_info_flags)

            return {
                "red_flags": red_flags,
                "total_count": len(red_flags),
                "high_severity_count": len([f for f in red_flags if f["severity"] == "high"]),
                "medium_severity_count": len([f for f in red_flags if f["severity"] == "medium"]),
                "low_severity_count": len([f for f in red_flags if f["severity"] == "low"]),
            }

        except Exception as e:
            logger.error(f"Red flag detection error: {str(e)}")
            return {"red_flags": [], "total_count": 0}

    def _detect_employment_gaps(self, experience: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect significant gaps in employment history"""
        flags = []

        if len(experience) < 2:
            return flags

        # Sort by end date (most recent first)
        sorted_exp = sorted(
            experience,
            key=lambda x: x.get("end_date", "9999-12-31"),
            reverse=True
        )

        for i in range(len(sorted_exp) - 1):
            current = sorted_exp[i]
            next_job = sorted_exp[i + 1]

            try:
                if current.get("end_date") and next_job.get("start_date"):
                    end_date = date_parser.parse(current["end_date"])
                    start_date = date_parser.parse(next_job["start_date"])

                    gap_months = (start_date - end_date).days / 30

                    if gap_months > 6:  # Gap longer than 6 months
                        severity = "high" if gap_months > 12 else "medium"
                        flags.append({
                            "type": "employment_gap",
                            "severity": severity,
                            "description": f"Employment gap of approximately {int(gap_months)} months detected",
                            "details": {
                                "gap_months": int(gap_months),
                                "between": [current.get("company"), next_job.get("company")],
                            }
                        })
            except Exception as e:
                logger.warning(f"Error parsing dates for gap detection: {str(e)}")
                continue

        return flags

    def _detect_job_hopping(self, experience: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect frequent job changes (job hopping pattern)"""
        flags = []

        if len(experience) < 3:
            return flags

        short_tenures = 0
        total_jobs = len(experience)

        for exp in experience:
            try:
                if exp.get("start_date") and exp.get("end_date"):
                    start = date_parser.parse(exp["start_date"])
                    end = date_parser.parse(exp["end_date"])
                    tenure_months = (end - start).days / 30

                    if tenure_months < 12:  # Less than 1 year
                        short_tenures += 1
            except Exception as e:
                logger.warning(f"Error parsing dates for job hopping detection: {str(e)}")
                continue

        # If more than 50% of jobs were less than 1 year
        if total_jobs > 0 and (short_tenures / total_jobs) > 0.5:
            flags.append({
                "type": "job_hopping",
                "severity": "medium",
                "description": f"Pattern of frequent job changes detected ({short_tenures} out of {total_jobs} positions with tenure < 1 year)",
                "details": {
                    "short_tenure_count": short_tenures,
                    "total_positions": total_jobs,
                    "percentage": round((short_tenures / total_jobs) * 100, 2),
                }
            })

        return flags

    def _detect_inconsistencies(self, resume_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Detect inconsistencies in resume data"""
        flags = []

        # Check for overlapping employment dates
        experience = resume_data.get("experience", [])
        if len(experience) >= 2:
            for i, exp1 in enumerate(experience):
                for exp2 in experience[i+1:]:
                    if self._dates_overlap(exp1, exp2):
                        flags.append({
                            "type": "overlapping_employment",
                            "severity": "low",
                            "description": "Overlapping employment dates detected (may indicate concurrent roles or data entry error)",
                            "details": {
                                "positions": [exp1.get("position"), exp2.get("position")],
                                "companies": [exp1.get("company"), exp2.get("company")],
                            }
                        })

        return flags

    def _detect_missing_information(self, resume_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Detect missing critical information"""
        flags = []

        # Check for missing contact info
        contact_info = resume_data.get("contact_info", {})
        if not contact_info.get("email"):
            flags.append({
                "type": "missing_contact",
                "severity": "high",
                "description": "Email address not found in resume",
            })

        # Check for missing experience
        if not resume_data.get("experience"):
            flags.append({
                "type": "missing_experience",
                "severity": "medium",
                "description": "No work experience listed",
            })

        # Check for missing education
        if not resume_data.get("education"):
            flags.append({
                "type": "missing_education",
                "severity": "low",
                "description": "No education information found",
            })

        return flags

    def _dates_overlap(self, exp1: Dict[str, Any], exp2: Dict[str, Any]) -> bool:
        """Check if two employment periods overlap"""
        try:
            start1 = date_parser.parse(exp1.get("start_date", ""))
            end1 = date_parser.parse(exp1.get("end_date", datetime.now().isoformat()))
            start2 = date_parser.parse(exp2.get("start_date", ""))
            end2 = date_parser.parse(exp2.get("end_date", datetime.now().isoformat()))

            return (start1 <= end2) and (end1 >= start2)
        except Exception:
            return False
