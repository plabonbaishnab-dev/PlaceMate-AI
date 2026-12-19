
# import csv
# import re
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent

# INPUT_FILE = BASE_DIR / "dataset" / "sample_new_emails.txt"
# OUTPUT_FILE = BASE_DIR / "dataset" / "sample_new_emails.csv"

# def parse_emails(file_path):
#     with open(file_path, "r", encoding="utf-8") as file:
#         content = file.read()

#     # Split individual emails
#     raw_emails = re.split(r"\\{2}={40}", content)

#     emails = []

#     for raw_email in raw_emails:
#         raw_email = raw_email.strip()

#         if not raw_email:
#             continue

#         from_match = re.search(
#             r"^From:\s*(.+)$", raw_email, re.MULTILINE
#         )

#         subject_match = re.search(
#             r"^Subject:\s*(.+)$", raw_email, re.MULTILINE
#         )

#         if not from_match or not subject_match:
#             print("Warning: Could not parse an email.")
#             continue

#         sender = from_match.group(1).strip()
#         sender = sender.replace("\\@", "@").rstrip("\\")

#         subject = subject_match.group(1).strip()

#         body = raw_email[subject_match.end():].strip()

#         # Remove formatting backslashes at line endings
#         body = re.sub(r"\\[ \t]*(?=\r?$)", "", body, flags=re.MULTILINE)

#         emails.append({
#             "sender": sender,
#             "subject": subject,
#             "body": body
#         })

#     return emails


# emails = parse_emails(INPUT_FILE)

# with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
#     writer = csv.DictWriter(
#         file,
#         fieldnames=["sender", "subject", "body"]
#     )

#     writer.writeheader()
#     writer.writerows(emails)

# print("=" * 50)
# print("PlaceMate AI - Raw Email Parser")
# print("=" * 50)

# print("Emails parsed:", len(emails))
# print("CSV saved to:", OUTPUT_FILE)

# print("\nFirst 3 parsed emails:")

# for email in emails[:3]:
#     print("\nSubject:", email["subject"])
#     print("Sender:", email["sender"])
