# Smart Resume Analyzer

This project is a multi-agent system built using Google ADK.  
It analyzes a candidate’s resume against a job description and generates a structured evaluation report.

The goal is to automate resume screening and quickly identify how well a candidate matches a given role.

---

## How It Works

The system uses:

- A Root Agent to manage the workflow
- A Job Description Agent to extract required skills
- A Resume Analysis Agent to compare skills and calculate a match score
- A Report Agent to generate a clear markdown summary

The process follows a simple sequential flow:
Job Description → Resume Analysis → Match Score → Final Report

---

## Setup Instructions

1. Create a virtual environment:

   python3 -m venv .venv  
   source .venv/bin/activate  

2. Install required packages:

   pip install google-adk google-genai python-dotenv  

3. Create a `.env` file in the project root and add:

   GOOGLE_API_KEY=your_api_key_here  

---

## Running the Agent

From the project directory:

CLI mode:
adk run resume_root_agent  

Web interface:
adk web  

---

## Output

The system generates:
- Match percentage
- Matched skills
- Missing skills
- A formatted markdown report