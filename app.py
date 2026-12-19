
from web_auth import get_authorization_url, handle_oauth_callback
from process_emails import process_emails

import streamlit as st
import pandas as pd
from pathlib import Path


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"

PREDICTIONS_FILE = RESULTS_DIR / "batch_predictions.csv"
PLACEMENT_FILE = RESULTS_DIR / "extracted_events.csv"

st.set_page_config(
    page_title="PlaceMate AI",
    page_icon="📩",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

if "gmail_connected" not in st.session_state:
    st.session_state.gmail_connected = False

if "scan_completed" not in st.session_state:
    st.session_state.scan_completed = False


# ==========================================
# GMAIL AUTHENTICATION
# ==========================================

authentication_completed = handle_oauth_callback()

if authentication_completed:
    st.session_state.scan_completed = False
    st.success("Gmail connected successfully!")

if st.session_state.gmail_connected:

    st.success("Your Gmail account is connected.")

    if st.button("Disconnect Gmail"):

        st.session_state.gmail_connected = False
        st.session_state.scan_completed = False

        st.session_state.pop("gmail_credentials", None)
        st.session_state.pop("oauth_url", None)

        st.rerun()

else:

    authorization_url = get_authorization_url()

    st.markdown("### Connect your Gmail account")

    st.write(
        "Authorize PlaceMate AI to read your placement "
        "and internship-related emails."
    )

    st.markdown(
        f'<a href="{authorization_url}" target="_self">'
        '<button style="background-color:#4285F4; color:white; '
        'padding:10px 20px; border:none; border-radius:6px; '
        'cursor:pointer; font-size:16px;">'
        'Connect with Google</button></a>',
        unsafe_allow_html=True
    )


st.divider()


# ==========================================
# PAGE HEADER
# ==========================================

st.title("📩 PlaceMate AI")
st.caption("Your intelligent placement email tracker")

st.divider()


# ==========================================
# GMAIL SCANNING
# ==========================================

if st.session_state.gmail_connected:

    if st.button("🔄 Scan Gmail", type="primary"):

        with st.spinner("Fetching and processing your emails..."):

            try:

                process_emails(
                    credentials=st.session_state.gmail_credentials
                )

                st.session_state.scan_completed = True

                st.success("Gmail scan completed successfully!")

                st.rerun()

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# ==========================================
# DASHBOARD
# ==========================================

if not st.session_state.gmail_connected:

    st.info("Connect your Gmail account to get started.")

elif not st.session_state.scan_completed:

    st.info(
        "Gmail connected! Click Scan Gmail to analyse your emails."
    )

elif not PREDICTIONS_FILE.exists() or not PLACEMENT_FILE.exists():

    st.warning("No processed email data found. Please scan Gmail again.")

else:

    # ==========================================
    # LOAD DATA
    # ==========================================

    predictions = pd.read_csv(PREDICTIONS_FILE).fillna("")
    placements = pd.read_csv(PLACEMENT_FILE).fillna("")

    total_emails = len(predictions)
    placement_count = len(placements)
    other_count = total_emails - placement_count


    # ==========================================
    # METRICS
    # ==========================================

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Emails Scanned", total_emails)
    col2.metric("Placement Emails", placement_count)
    col3.metric("Other Emails", other_count)


    st.divider()


    # ==========================================
    # PLACEMENT EMAILS
    # ==========================================

    st.subheader("🎯 Placement Emails")

    if placements.empty:

        st.info("No placement-related emails found.")

    else:

        for index, row in placements.iterrows():

            company = row["company"]
            subject = row["subject"]
            sender = row["sender"]
            body = row["body"]
            deadline = row["application_deadline"]

            with st.expander(
                company if company != "Unknown" else subject
            ):

                st.write("**Subject:**", subject)
                st.write("**Sender:**", sender)

                if company != "Unknown":
                    st.write("**Company:**", company)
                else:
                    st.write("**Company:** Not identified")

                if deadline != "Not available":
                    st.write("**Extracted Date:**", deadline)
                else:
                    st.write("**Extracted Date:** Not available")

                st.write("**Email Body:**")

                st.text_area(
                    label="",
                    value=body,
                    height=200,
                    max_chars=None,
                    key=f"body_{index}"
                )


st.divider()

st.caption("PlaceMate AI | Intelligent Placement Email Management")
