from resume_root_agent.tools.report_generator import generate_markdown_report


class ReportGeneratorAgent:
    """
    Generates final formatted report.
    """

    def __init__(self):
        pass

    def generate_report(self, analysis_result: dict) -> str:
        return generate_markdown_report(analysis_result)
