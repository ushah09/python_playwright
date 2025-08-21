import PyPDF2
from typing import Dict, Any


def extract_pdf_text(pdf_path: str) -> str:
    """
    Extract all text from a PDF file.
    """
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
    return text


def extract_benefit_details(pdf_text: str) -> Dict[str, Any]:
    """
    Parse the PDF text and extract key benefit details.
    Returns a dictionary with keys like 'employee_name', 'dependents', 'per_pay_period', etc.
    """
    details = {}
    # Example extraction logic (update as needed for actual PDF format)
    import re
    name_match = re.search(r"Employee Name[:\s]+([A-Za-z\s]+)", pdf_text)
    if name_match:
        details['employee_name'] = name_match.group(1).strip()
    dependents_match = re.search(r"Dependents[:\s]+([A-Za-z,\s]+)", pdf_text)
    if dependents_match:
        details['dependents'] = [d.strip() for d in dependents_match.group(1).split(',')]
    pay_period_match = re.search(r"Per Pay Period[:\s]+\$([0-9.,]+)", pdf_text)
    if pay_period_match:
        details['per_pay_period'] = pay_period_match.group(1)
    return details
