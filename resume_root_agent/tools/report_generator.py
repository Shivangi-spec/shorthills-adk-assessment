def generate_markdown_report(data: dict) -> str:
    """
    Generates markdown formatted resume analysis report.
    """

    report = f"""
# Resume Analysis Report

## Match Percentage
{data['match_percentage']}%

## Matched Skills
{', '.join(data['matched_skills'])}

## Missing Skills
{', '.join(data['missing_skills'])}

"""

    return report