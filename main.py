# import csv
# from pathlib import Path

# import joblib
# import spacy
# import dateparser
# import re

# # Load trained classifier and NLP model
# classifier = joblib.load("models/email_classifier.joblib")
# nlp = spacy.load("en_core_web_sm")

# def save_to_csv(subject, company, role, dates):

#     results_dir = Path("results")
#     results_dir.mkdir(exist_ok=True)

#     file_path = results_dir / "extracted_events.csv"

#     file_exists = file_path.exists()

#     with open(file_path, "a", newline="", encoding="utf-8") as file:

#         writer = csv.DictWriter(
#             file,
#             fieldnames=[
#                 "subject",
#                 "company",
#                 "job_role",
#                 "application_deadline",
#                 "assessment_date",
#                 "interview_date"
#             ]
#         )

#         if not file_exists:
#             writer.writeheader()

#         writer.writerow({
#             "subject": subject,
#             "company": company or "",
#             "job_role": role or "",
#             "application_deadline": dates["Application Deadline"] or "",
#             "assessment_date": dates["Assessment Date"] or "",
#             "interview_date": dates["Interview Date"] or ""
#         })

#     print("\nOpportunity saved to:", file_path)

# def extract_information(subject, body):

#     email_text = subject + "\n" + body
#     doc = nlp(email_text)

#     # Extract company
#     company = None

#     for entity in doc.ents:
#         if entity.label_ == "ORG":
#             company = entity.text
#             break

#     # Extract job role
#     role_patterns = [
#         r"Software Engineering Internship",
#         r"Software Engineer Intern",
#         r"Data Science Intern",
#         r"Machine Learning Intern",
#         r"Web Development Intern"
#     ]

#     role = None

#     for pattern in role_patterns:
#         match = re.search(pattern, email_text, re.IGNORECASE)
#         if match:
#             role = match.group()
#             break

#     # Extract contextual dates
#     date_types = {
#         "Application Deadline": [
#             "application deadline",
#             "last date to apply",
#             "apply before",
#             "registration deadline"
#         ],
#         "Assessment Date": [
#             "assessment on",
#             "test on",
#             "online assessment on",
#             "exam on"
#         ],
#         "Interview Date": [
#             "interview on",
#             "interviews are scheduled for",
#             "interview scheduled on"
#         ]
#     }

#     extracted_dates = {}

#     for category, phrases in date_types.items():

#         extracted_dates[category] = None

#         for phrase in phrases:

#             pattern = (
#                 re.escape(phrase)
#                 + r"\s+(?:is\s+)?(\d{1,2}\s+[A-Za-z]+\s+\d{4})"
#             )

#             match = re.search(pattern, email_text, re.IGNORECASE)

#             if match:
#                 parsed = dateparser.parse(match.group(1))

#                 if parsed:
#                     extracted_dates[category] = parsed.strftime("%Y-%m-%d")
#                     break

#     return company, role, extracted_dates


# # Main program
# print("=" * 55)
# print("             PlaceMate AI")
# print("=" * 55)

# subject = input("\nEnter email subject: ")

# print("\nEnter email body (type END to finish):")

# body_lines = []

# while True:
#     line = input()

#     if line.strip() == "END":
#         break

#     body_lines.append(line)

# body = "\n".join(body_lines)

# # Classification
# prediction = classifier.predict([subject + " " + body])[0]

# print("\nClassification:", prediction)

# # Extract only if placement-related
# if prediction == "Placement":

#     company, role, dates = extract_information(subject, body)

#     print("\nExtracted Information")
#     print("-" * 40)

#     print("Company:", company or "Not found")
#     print("Job Role:", role or "Not found")
    
#     for category, date in dates.items():
#         print(category + ":", date or "Not found")

#     save_to_csv(subject, company, role, dates)

# else:
#     print("\nThis email is not placement-related.")
#     print("No information extraction performed.")

# print("\nProcessing completed!")
