
from pathlib import Path
import base64
import hashlib
import hmac
import secrets
import time
import json
import os

import streamlit as st
from google_auth_oauthlib.flow import Flow

BASE_DIR = Path(__file__).resolve().parent

CLIENT_FILE = BASE_DIR / "web_credentials.json"
SECRET_FILE = BASE_DIR / ".oauth_state_secret"
PENDING_FILE = BASE_DIR / ".oauth_pending.json"

REDIRECT_URI = "http://localhost:8501/"
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_secret():

    if not SECRET_FILE.exists():
        SECRET_FILE.write_bytes(secrets.token_bytes(32))

    return SECRET_FILE.read_bytes()


def create_signed_state():

    timestamp = str(int(time.time()))
    nonce = secrets.token_urlsafe(32)

    payload = f"{timestamp}:{nonce}"

    signature = hmac.new(
        get_secret(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()

    return f"{payload}:{signature}"


def verify_state(state):

    try:
        timestamp, nonce, signature = state.split(":")
        payload = f"{timestamp}:{nonce}"

        expected_signature = hmac.new(
            get_secret(),
            payload.encode(),
            hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(signature, expected_signature):
            return False

        if abs(int(time.time()) - int(timestamp)) > 600:
            return False

        return True

    except (ValueError, TypeError):
        return False


def save_pending_auth(state, verifier):

    pending = {}

    if PENDING_FILE.exists():
        try:
            pending = json.loads(PENDING_FILE.read_text())
        except (json.JSONDecodeError, OSError):
            pending = {}

    # Remove expired entries
    now = int(time.time())

    pending = {
        key: value
        for key, value in pending.items()
        if now - value["created_at"] <= 600
    }

    pending[state] = {
        "code_verifier": verifier,
        "created_at": now
    }

    PENDING_FILE.write_text(json.dumps(pending))
    os.chmod(PENDING_FILE, 0o600)


def get_pending_verifier(state):

    if not PENDING_FILE.exists():
        return None

    try:
        pending = json.loads(PENDING_FILE.read_text())
        entry = pending.get(state)

        if not entry:
            return None

        if int(time.time()) - entry["created_at"] > 600:
            return None

        return entry["code_verifier"]

    except (json.JSONDecodeError, KeyError, OSError):
        return None


def delete_pending_auth(state):

    if not PENDING_FILE.exists():
        return

    try:
        pending = json.loads(PENDING_FILE.read_text())
        pending.pop(state, None)
        PENDING_FILE.write_text(json.dumps(pending))
    except (json.JSONDecodeError, OSError):
        pass


def create_oauth_flow(state=None):

    flow = Flow.from_client_secrets_file(
        CLIENT_FILE,
        scopes=SCOPES,
        state=state
    )

    flow.redirect_uri = REDIRECT_URI

    return flow


def get_authorization_url():

    if st.session_state.get("oauth_url"):
        return st.session_state.oauth_url

    state = create_signed_state()

    flow = create_oauth_flow(state=state)

    authorization_url, _ = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent"
    )

    if not flow.code_verifier:
        raise RuntimeError("PKCE code verifier was not generated.")

    save_pending_auth(state, flow.code_verifier)

    st.session_state.oauth_url = authorization_url

    return authorization_url


def handle_oauth_callback():

    code = st.query_params.get("code")
    returned_state = st.query_params.get("state")

    if not code:
        return False

    if not returned_state or not verify_state(returned_state):
        st.error("OAuth state verification failed. Please try again.")
        st.query_params.clear()
        st.session_state.pop("oauth_url", None)
        return False

    verifier = get_pending_verifier(returned_state)

    if not verifier:
        st.error("OAuth login expired. Please connect Gmail again.")
        st.query_params.clear()
        st.session_state.pop("oauth_url", None)
        return False

    flow = create_oauth_flow(state=returned_state)
    flow.code_verifier = verifier

    try:
        flow.fetch_token(code=code)

        st.session_state.gmail_credentials = flow.credentials
        st.session_state.gmail_connected = True

        delete_pending_auth(returned_state)

        st.session_state.pop("oauth_url", None)
        st.query_params.clear()

        return True

    except Exception as e:
        delete_pending_auth(returned_state)
        st.session_state.pop("oauth_url", None)
        st.error(f"Gmail authentication failed: {e}")
        st.query_params.clear()
        return False
