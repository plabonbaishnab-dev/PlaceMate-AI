
import os
import base64
import joblib
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def authenticate_gmail():

    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )

            creds = flow.run_local_server(
                port=0,
                open_browser=False
            )

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)

    return service


def decode_email_body(payload):

    body = ""

    if "parts" in payload:

        for part in payload["parts"]:
            body += decode_email_body(part)

    else:

        if payload.get("mimeType") == "text/plain":

            data = payload.get("body", {}).get("data")

            if data:
                decoded = base64.urlsafe_b64decode(data)
                body = decoded.decode("utf-8", errors="replace")

    return body


def fetch_emails(max_results=20, credentials=None):

    if credentials:
        service = build("gmail", "v1", credentials=credentials)
    else:
        service = authenticate_gmail()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for message in messages:

        msg = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = msg["payload"].get("headers", [])

        email_data = {}

        for header in headers:

            name = header["name"].lower()

            if name in ["from", "subject", "date"]:
                email_data[name] = header["value"]

        body = decode_email_body(msg["payload"])

        emails.append({
            "id": msg["id"],
            "sender": email_data.get("from", ""),
            "subject": email_data.get("subject", ""),
            "date": email_data.get("date", ""),
            "body": body
        })

    return emails


if __name__ == "__main__":

    emails = fetch_emails(max_results=10)

    print("\n========== GMAIL FETCH SUMMARY ==========")
    print("Total emails fetched:", len(emails))

    for index, email in enumerate(emails, start=1):

        print(f"\n---------- EMAIL {index} ----------")
        print("From:", email["sender"])
        print("Subject:", email["subject"])
        print("Date:", email["date"])
        print("Body:", email["body"][:300])
