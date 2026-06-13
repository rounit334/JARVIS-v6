import os
import sys
sys.path.append("E:/JARVIS")
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
import email

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
]

CREDENTIALS_FILE = "E:/JARVIS/config/credentials.json"
TOKEN_FILE = "E:/JARVIS/config/gmail_token.json"

def get_gmail_service():
    try:
        creds = None
        if os.path.exists(TOKEN_FILE):
            creds = Credentials.from_authorized_user_file(
                TOKEN_FILE, SCOPES)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    CREDENTIALS_FILE, SCOPES)
                creds = flow.run_local_server(
                    port=0,
                    success_message="JARVIS Gmail connected Sir! Close this tab!"
                )

            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())

        service = build('gmail', 'v1', credentials=creds)
        return service

    except Exception as e:
        print(f"Gmail service error: {str(e)}")
        return None

def get_unread_emails(max_results=5):
    try:
        service = get_gmail_service()
        if not service:
            return "Could not connect to Gmail Sir!"

        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX', 'UNREAD'],
            maxResults=max_results
        ).execute()

        messages = results.get('messages', [])

        if not messages:
            return "No unread emails Sir!"

        email_list = f"You have {len(messages)} unread emails Sir! "

        for msg in messages[:3]:
            msg_detail = service.users().messages().get(
                userId='me',
                id=msg['id'],
                format='metadata',
                metadataHeaders=['From', 'Subject']
            ).execute()

            headers = msg_detail['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')

            # Clean sender name
            sender = sender.split('<')[0].strip()
            email_list += f"From {sender}: {subject}. "

        return email_list

    except Exception as e:
        return f"Gmail error Sir! {str(e)}"

def get_latest_email():
    try:
        service = get_gmail_service()
        if not service:
            return "Could not connect to Gmail Sir!"

        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX'],
            maxResults=1
        ).execute()

        messages = results.get('messages', [])

        if not messages:
            return "No emails found Sir!"

        msg_detail = service.users().messages().get(
            userId='me',
            id=messages[0]['id'],
            format='metadata',
            metadataHeaders=['From', 'Subject', 'Date']
        ).execute()

        headers = msg_detail['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
        sender = sender.split('<')[0].strip()

        return f"Latest email from {sender} Sir! Subject: {subject}"

    except Exception as e:
        return f"Gmail error Sir! {str(e)}"

def check_email_count():
    try:
        service = get_gmail_service()
        if not service:
            return "Could not connect to Gmail Sir!"

        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX', 'UNREAD']
        ).execute()

        count = results.get('resultSizeEstimate', 0)
        return f"You have approximately {count} unread emails Sir!"

    except Exception as e:
        return f"Gmail error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Gmail Integration...")
    print(check_email_count())
    print(get_unread_emails())