
from checker.ai_service import analyze_resume

resume = """
Python Backend Developer

Skills:
Python, Django, Django REST Framework,
PostgreSQL, HTML, CSS, Git.

Projects:
1. ResumeIQ - Built using Django.
2. Tweet Application - Built using Django.

Experience:
Developed REST APIs and performed database operations.
"""

job = """
We are looking for a Python Backend Developer.

Requirements:
Python, Django, Django REST Framework,
PostgreSQL, Docker, Redis.

Experience with REST API development
and database management is required.
"""

result = analyze_resume(resume, job)

print("Overall Score:", result["overall_score"])

print("\nSkills Analysis:")
print(result["skills_analysis"])

print("\nExperience Analysis:")
print(result["experience_analysis"])

print("\nProject Analysis:")
print(result["project_analysis"])

print("\nSuggestions:")
print(result["improvement_suggestions"])
