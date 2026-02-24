# Smart Resume Analyzer

## Problem Statement

Recruiters often spend a significant amount of time manually reviewing resumes to check whether candidates meet the required skills for a specific role. This process can be repetitive and inconsistent.

The goal of this project is to build a multi-agent system using Google ADK that automates resume evaluation against a given job description.

The system should:
- Read and understand the job description.
- Identify the core technical skills required for the role.
- Analyze the candidate’s resume.
- Compare resume skills with job requirements.
- Highlight matched and missing skills.
- Generate a clear and structured report summarizing the results.

## Architecture Overview

The system follows a modular multi-agent design:

- **Root Agent (Orchestrator)**  
  Coordinates the complete workflow and manages interactions between sub-agents.

- **JDAnalyzerAgent**  
  Extracts relevant skills from the job description text.

- **ResumeAnalyzerAgent**  
  Compares extracted job skills with the resume content and calculates the match score.

- **ReportGeneratorAgent**  
  Produces a formatted markdown summary of the analysis.

## Tools Implemented

To enhance functionality, the system includes:

- Built-in `google_search` tool (as required by ADK guidelines)
- `extract_pdf_text()` – Reads resume content from file
- `calculate_match_score()` – Computes skill match percentage
- `generate_markdown_report()` – Formats the final output

## Orchestration Pattern

The system follows a sequential orchestration pattern:

Job Description → Skill Extraction → Resume Matching → Report Generation → Final Output