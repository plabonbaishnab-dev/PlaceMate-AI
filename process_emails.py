from gmail_reader import fetch_emails
import pandas as pd
import joblib
from pathlib import Path
from extract_information import extract_information

BASE_DIR = Path(__file__).resolve().parent


MODEL_FILE = BASE_DIR / "models" / "email_classifier.joblib"
RESULTS_DIR = BASE_DIR / "results"

PREDICTIONS_FILE = RESULTS_DIR / "batch_predictions.csv"
EVENTS_FILE = RESULTS_DIR / "extracted_events.csv"


def process_emails(credentials=None):

    model = joblib.load(MODEL_FILE)

    emails = fetch_emails(max_results=50, credentials=credentials)
    df = pd.DataFrame(emails).fillna("")

    predictions = []
    placement_emails = []

    for _, row in df.iterrows():

        sender = row["sender"]
        subject = row["subject"]
        body = row["body"]
        message_id = row["id"]

        email_text = subject + " " + body

        prediction = model.predict([email_text])[0]

        predictions.append({
            "sender": sender,
            "subject": subject,
            "predicted_label": prediction,
            "message_id": message_id,
        })

        if prediction == "Placement":

            company, role, dates = extract_information(subject, body)

            placement_emails.append({
                "sender": sender,
                "subject": subject,
                "company": company if company else "Unknown",
                "body": body,
                "application_deadline": dates["Application Deadline"] or "Not available",
                "message_id": message_id,
            })

    RESULTS_DIR.mkdir(exist_ok=True)

    pd.DataFrame(predictions).to_csv(
        PREDICTIONS_FILE, index=False
    )

    pd.DataFrame(
        placement_emails,
        columns=[
            "sender",
            "subject",
            "company",
            "body",
            "application_deadline",
            "message_id"   
        ]
    ).to_csv(EVENTS_FILE, index=False)

    print("\n========== PROCESSING SUMMARY ==========")
    print("Total emails:", len(df))
    print("Placement emails:", len(placement_emails))
    print("Other emails:", len(df) - len(placement_emails))

    print("\nSaved files:")
    print("Predictions:", PREDICTIONS_FILE)
    print("Placement emails:", EVENTS_FILE)


if __name__ == "__main__":
    process_emails()
