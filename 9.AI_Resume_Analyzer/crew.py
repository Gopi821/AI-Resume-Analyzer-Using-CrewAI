
from crewai import Crew, Process

from agents.resume_agent import resume_analyzer
from tasks.resume_task import resume_analysis_task

resume_crew = Crew(
    agents=[resume_analyzer],
    tasks=[resume_analysis_task],
    process=Process.sequential,
    verbose=True
)
