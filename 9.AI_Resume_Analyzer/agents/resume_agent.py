
import os
from dotenv import load_dotenv
from crewai import Agent, LLM

load_dotenv()

# Connect Gemini LLM
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create Resume Analyzer Agent
resume_analyzer = Agent(
    role="Resume Analysis Specialist",

    goal=(
        "Analyze candidate resumes and identify "
        "skills, education, projects and experience."
    ),

    backstory=(
        "You are an experienced technical recruiter "
        "specialized in Python, Data Science, AI "
        "and Machine Learning roles."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)
