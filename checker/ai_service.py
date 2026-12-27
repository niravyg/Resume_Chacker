
import os
import json

from dotenv import load_dotenv
from google import genai


# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env")


# Create Gemini client
client = genai.Client(api_key=API_KEY)


def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an expert technical recruiter.

    Analyze the candidate's resume against the given job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Analyze these three areas:

    1. Technical skills:
       - Identify matching technical skills.
       - Identify missing required skills.
       - Identify partially matching skills.
       - Give evidence from the resume for each matched skill.

    2. Relevant experience:
       - Evaluate experience relevant to the job.
       - Identify strengths and gaps.
       - Do not assume experience that is not mentioned.

    3. Project relevance:
       - Evaluate how relevant the candidate's projects are.
       - Explain why each project is relevant.
       - Suggest improvements.

    IMPORTANT:
    - Only use information supported by the resume.
    - Do not invent skills, projects or experience.
    - A skill not mentioned in the resume is not necessarily
      a skill the candidate does not know.
    - Give scores from 0 to 100 for each category.
    - Evaluate the resume against the job requirements.
    - Return valid JSON only. No Markdown or explanations outside JSON.

    Return this exact JSON structure:

    {{
        "summary": "Short overall assessment",

        "skills_analysis": {{
            "score": 0,
            "matched_skills": [
                {{
                    "skill": "Python",
                    "evidence": "Evidence from resume"
                }}
            ],
            "missing_skills": [],
            "partial_skills": []
        }},

        "experience_analysis": {{
            "score": 0,
            "assessment": "Experience assessment",
            "strengths": [],
            "gaps": []
        }},

        "project_analysis": {{
            "score": 0,
            "relevant_projects": [
                {{
                    "name": "Project name",
                    "reason": "Reason for relevance"
                }}
            ],
            "improvements": []
        }},

        "improvement_suggestions": []
    }}
    """

    try:
        # Generate response using Gemini
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "temperature": 0
            }
        )

        # Convert JSON response into Python dictionary
        analysis = json.loads(response.text)

        # Extract individual scores
        skills_score = float(
            analysis["skills_analysis"]["score"]
        )

        experience_score = float(
            analysis["experience_analysis"]["score"]
        )

        project_score = float(
            analysis["project_analysis"]["score"]
        )

        # Validate scores
        scores = [
            skills_score,
            experience_score,
            project_score
        ]

        if any(score < 0 or score > 100 for score in scores):
            raise ValueError("AI returned an invalid score")

        # Calculate overall score
        overall_score = (
            (skills_score * 0.40)
            + (experience_score * 0.30)
            + (project_score * 0.30)
        )

        # Add overall score to analysis dictionary
        analysis["overall_score"] = round(overall_score, 2)

        return analysis

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ValueError(
            f"Invalid analysis response from Gemini: {error}"
        ) from error
    except Exception as error:
        raise RuntimeError(
            f"Gemini API request failed: {error}"
        ) from error