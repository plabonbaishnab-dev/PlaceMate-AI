
import csv
import re
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

# Email separator
SEPARATOR = r"\\========================================"


def extract_emails(file_path, label):
    emails = []

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    # Split emails using the separator
    raw_emails = re.split(SEPARATOR, content)

    for raw_email in raw_emails:
        raw_email = raw_email.strip()

        if not raw_email:
            continue

        # Extract sender
        from_match = re.search(
            r"^From:\s*(.+)$", raw_email, re.MULTILINE
        )

        # Extract subject
        subject_match = re.search(
            r"^Subject:\s*(.+)$", raw_email, re.MULTILINE
        )

        if not from_match or not subject_match:
            print("WARNING: Could not parse an email.")
            continue

        sender = from_match.group(1).strip().replace("\\", "")
        subject = subject_match.group(1).strip().replace("\\", "")

        # Everything after Subject becomes the body
        body_start = subject_match.end()
        body = raw_email[body_start:].strip()

        # Remove trailing backslashes used by Gemini for formatting
        body = re.sub(r"\\\s*\n", "\n", body)

        emails.append({
            "sender": sender,
            "subject": subject,
            "body": body,
            "label": label
        })

    return emails


# Read both datasets
placement_emails = extract_emails(
    DATASET_DIR / "placement_emails.txt", "Placement"
)

other_emails = extract_emails(
    DATASET_DIR / "other_emails.txt", "Other"
)

all_emails = placement_emails + other_emails

# Save as CSV
output_file = DATASET_DIR / "emails.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["sender", "subject", "body", "label"]
    )

    writer.writeheader()
    writer.writerows(all_emails)


# Display results
print("CSV conversion completed!")
print("Placement emails:", len(placement_emails))
print("Other emails:", len(other_emails))
print("Total emails:", len(all_emails))
print("Saved to:", output_file)

