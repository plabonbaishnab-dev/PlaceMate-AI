# PlaceMate AI 📩

An ML-powered placement assistant that helps college students track placement and internship opportunities directly from their Gmail inbox.

## 🚀 Overview

PlaceMate AI automatically scans Gmail emails, identifies placement and internship-related messages using Machine Learning, extracts important information, and organizes opportunities through an interactive dashboard.

## ✨ Features

- **Gmail Integration:** Fetches emails directly from the user's Gmail inbox.
- **Email Classification:** Uses a Machine Learning model to classify emails into Placement and Other categories.
- **Information Extraction:** Extracts company names, job roles, and important dates from placement emails.
- **Batch Processing:** Processes multiple emails in a single scan.
- **Interactive Dashboard:** Displays placement emails and extracted information.
- **Google Calendar Integration:** Planned feature for creating reminders for important recruitment dates.

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas & NumPy
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- spaCy
- Dateparser
- Gmail API
- Google OAuth 2.0

## 📂 Project Structure

```text
PlaceMate_AI/
├── dataset/
├── models/
├── notebooks/
├── results/
├── app.py
├── web_auth.py
├── gmail_reader.py
├── process_emails.py
├── extract_information.py
├── train_model.py
├── classify_email.py
├── batch_process.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/plabonbaishnab-dev/PlaceMate_AI.git
cd PlaceMate_AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gmail API

- Create a project in Google Cloud Console.
- Enable the Gmail API.
- Configure OAuth 2.0 credentials.
- Add the required OAuth redirect URI.
- Place your OAuth credentials in the project root using the expected filenames.

**Important:** Never upload OAuth credentials, tokens, or personal Gmail data to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 🧠 Machine Learning

The project uses a TF-IDF vectorizer with Logistic Regression to classify incoming emails.

The model is trained using a labelled dataset containing placement-related and non-placement emails.

## 🔮 Future Improvements

- Google Calendar reminder creation.
- Improved date and company extraction.
- Better classification through additional training data.
- Automated tracking of application and recruitment status.
- Enhanced dashboard and analytics.

## 👨‍💻 Author

**Plabon Baishnab**

B.Tech CSE (AI & ML)  
VIT Chennai

---

*PlaceMate AI — Never miss a placement opportunity.*
