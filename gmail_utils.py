from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
import os
import base64
import re

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def authenticate_gmail():
    creds = None

    # Try loading from cached token.json
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # If token exists but expired, refresh it using refresh_token
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            # Save refreshed token
            with open("token.json", "w") as token_file:
                token_file.write(creds.to_json())
        except Exception as e:
            print("Failed to refresh token, starting new OAuth flow:", e)
            creds = None

    # If no valid creds, run OAuth flow once
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(
            port=8080, 
            access_type="offline", 
            prompt="consent")
        with open("token.json", "w") as token_file:
            token_file.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)

def logout_gmail():
    """Remove the saved token to log out the user."""
    if os.path.exists("token.json"):
        os.remove("token.json")


def clean_html(raw):

    text = re.sub(r"<style[^>]*>.*?</style>", "", raw, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<script[^>]*>.*?</script>", "", text, flags=re.DOTALL | re.IGNORECASE)

    text = re.sub(r"<[^>]+>", " ", text)

    text = re.sub(r"[\u00ad\u200b\u200c\u200d\u2060\ufeff͏]+", "", text)

    text = re.sub(r"\s{2,}", " ", text).strip()
    return text

def extract_body(payload):
    """Recursively extract and clean text from email payload."""
    if "parts" in payload:
        plain, html = "", ""
        for part in payload["parts"]:
            result = extract_body(part)
            if part.get("mimeType") == "text/plain" and result:
                plain = result
            elif part.get("mimeType") == "text/html" and result:
                html = result
        return plain or html  # prefer plain, fall back to cleaned HTML

    mime = payload.get("mimeType", "")
    data = payload.get("body", {}).get("data", "")
    if not data:
        return ""

    decoded = base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

    if mime == "text/plain":
        return decoded.strip()
    elif mime == "text/html":
        return clean_html(decoded)

    return ""


def get_recent_emails(service, max_results=15):
    results = service.users().messages().list(
        userId="me", maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me", id=msg["id"]
        ).execute()

        payload = msg_data["payload"]
        headers = payload["headers"]

        subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No Subject")
        sender  = next((h["value"] for h in headers if h["name"] == "From"), "Unknown Sender")
        date    = next((h["value"] for h in headers if h["name"] == "Date"), "")
        body    = extract_body(payload)

        emails.append({
            "id": msg["id"],
            "subject": subject,
            "sender": sender,
            "date": date,
            "body": body
        })

    return emails