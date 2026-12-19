
import spacy
import dateparser
import re
from datetime import datetime

nlp = spacy.load("en_core_web_sm")


def extract_information(subject, body):

    email_text = subject + "\n" + body
    doc = nlp(email_text)

    
    # ==========================================
    # 1. EXTRACT COMPANY
    # ==========================================

    company = None

    excluded_names = [
        "university",
        "college",
        "department",
        "placement office",
        "placement cell",
        "internship office",
        "career development office",
        "applications under review",
        "upcoming recruitment process",
        "dear students",
        "pre-placement talk",
        "shortlisted candidates",
        "technical interview round",
        "internship selection update"
    ]
    role = None
    def valid_company(candidate):

        candidate = candidate.strip(" ,.-–:")

        return (
            candidate
            and not any(
                excluded in candidate.lower()
                for excluded in excluded_names
            )
        )

    # First: Look for explicit company name fields
    explicit_patterns = [
        r"Company\s+Name\s*:\s*([^\n\r]+)",
        r"Organization\s+Name\s*:\s*([^\n\r]+)",
        r"Employer\s*:\s*([^\n\r]+)"
    ]

    for pattern in explicit_patterns:

        match = re.search(
            pattern,
            body,
            re.IGNORECASE
        )

        if match:

            candidate = match.group(1).strip()

            if valid_company(candidate):
                company = candidate
                break

    # Second: Look for company names following "at" or "by"
    company_patterns = [
        r"\bat\s+([A-Z][A-Za-z0-9&.-]*(?:\s+[A-Z][A-Za-z0-9&.-]*){0,3})",
        r"\bby\s+([A-Z][A-Za-z0-9&.-]*(?:\s+[A-Z][A-Za-z0-9&.-]*){0,3})"
    ]

    if not company:

        for pattern in company_patterns:

            match = re.search(pattern, subject)

            if match and valid_company(match.group(1)):
                company = match.group(1)
                break

    # Third: Check organizations identified by spaCy
    if not company:

        organizations = [
            ent.text.strip()
            for ent in doc.ents
            if ent.label_ == "ORG"
            and valid_company(ent.text)
        ]

        for organization in organizations:

            if organization.lower() in subject.lower():
                company = organization
                break

        if not company:

            for organization in organizations:

                if organization.lower() in body.lower():
                    company = organization
                    break

    # Fourth: Look for company names in the body
    if not company:

        for pattern in company_patterns:

            match = re.search(pattern, body)

            if match and valid_company(match.group(1)):
                company = match.group(1)
                break

    # ==========================================
    # 3. EXTRACT EARLIEST DATE
    # ==========================================

    extracted_dates = {
        "Application Deadline": None
    }

    found_dates = []

    for entity in doc.ents:

        if entity.label_ == "DATE":

            parsed_date = dateparser.parse(
                entity.text,
                settings={
                    "PREFER_DATES_FROM": "future",
                    "RELATIVE_BASE": datetime.now()
                }
            )

            if parsed_date:
                found_dates.append(parsed_date)

    # Select the earliest date
    if found_dates:

        earliest_date = min(found_dates)

        extracted_dates["Application Deadline"] = (
            earliest_date.strftime("%Y-%m-%d")
        )

    # ==========================================
    # 4. RETURN EXTRACTED INFORMATION
    # ==========================================

    return company, role, extracted_dates
