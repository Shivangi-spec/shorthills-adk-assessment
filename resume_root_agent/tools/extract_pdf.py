from pathlib import Path

def extract_pdf_text(filepath: str) -> str:
    """
    Reads a text-based resume file and returns raw text.
    For simplicity, supports .txt files.
    """
    try:
        file_path = Path(filepath)
        if not file_path.exists():
            return "File not found."

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    except Exception as e:
        return f"Error reading file: {str(e)}"