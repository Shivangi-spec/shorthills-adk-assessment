import os
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.tools import google_search

# Imports 
from resume_root_agent.sub_agents.jd_agent import JDAnalyzerAgent
from resume_root_agent.sub_agents.resume_agent import ResumeAnalyzerAgent
from resume_root_agent.sub_agents.report_agent import ReportGeneratorAgent
from resume_root_agent.tools.extract_pdf import extract_pdf_text


load_dotenv()


class ResumeRootAgent:
    """
    Root Orchestrator Agent.
    Manages workflow between sub-agents.
    """

    def __init__(self):
        self.jd_agent = JDAnalyzerAgent()
        self.resume_agent = ResumeAnalyzerAgent()
        self.report_agent = ReportGeneratorAgent()

    def run(self, jd_text: str, resume_file_path: str):

        required_skills = self.jd_agent.extract_skills(jd_text)

        resume_text = extract_pdf_text(resume_file_path)

        analysis = self.resume_agent.analyze_resume(required_skills, resume_text)

        report = self.report_agent.generate_report(analysis)

        return report


# ADK ENTRY POINT
root_agent = Agent(
    name="resume_root_agent",
    model="gemini-2.0-flash",
    description="Smart Resume Analyzer using multi-agent architecture.",
    tools=[google_search],
)
