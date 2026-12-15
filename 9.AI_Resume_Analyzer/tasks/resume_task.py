
from crewai import Task
from agents.resume_agent import resume_analyzer

resume_analysis_task = Task(
    description="""
    Analyze the following candidate resume against
    the given job description.

    CANDIDATE RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Perform the following analysis:

    1. Identify the candidate's technical skills.
    2. Identify education and projects.
    3. Find skills matching the job requirements.
    4. Identify missing or weak skills.
    5. Evaluate the candidate's suitability for this role.
    6. Suggest improvements to the candidate.

    Do not invent qualifications or experience.
    Base your analysis only on the provided information.
    """,

    expected_output="""
    A structured resume analysis with:
    1. Candidate Skills
    2. Education and Projects
    3. Matching Skills
    4. Missing Skills
    5. Overall Job Suitability
    6. Improvement Suggestions
    """,

    agent=resume_analyzer
)
