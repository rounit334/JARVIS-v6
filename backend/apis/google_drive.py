import os
import sys
sys.path.append("E:/JARVIS")
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

CREDENTIALS_FILE = "E:/JARVIS/config/credentials.json"
TOKEN_FILE = "E:/JARVIS/config/drive_token.json"

def get_drive_service():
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
                    success_message="JARVIS Drive connected Sir! Close this tab!"
                )

            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())

        service = build('drive', 'v3', credentials=creds)
        return service

    except Exception as e:
        print(f"Drive service error: {str(e)}")
        return None

def list_recent_files():
    try:
        service = get_drive_service()
        if not service:
            return "Could not connect to Google Drive Sir!"

        results = service.files().list(
            pageSize=5,
            orderBy='modifiedTime desc',
            fields="files(id, name, mimeType, modifiedTime)"
        ).execute()

        files = results.get('files', [])

        if not files:
            return "No files found in Drive Sir!"

        response = f"Here are your 5 recent files Sir! "
        for file in files:
            name = file['name']
            response += f"{name}. "

        return response

    except Exception as e:
        return f"Drive error Sir! {str(e)}"

def search_file(query):
    try:
        service = get_drive_service()
        if not service:
            return "Could not connect to Google Drive Sir!"

        results = service.files().list(
            q=f"name contains '{query}'",
            pageSize=5,
            fields="files(id, name, mimeType)"
        ).execute()

        files = results.get('files', [])

        if not files:
            return f"No files found matching {query} Sir!"

        response = f"Found {len(files)} files matching {query} Sir! "
        for file in files:
            name = file['name']
            response += f"{name}. "

        return response

    except Exception as e:
        return f"Drive search error Sir! {str(e)}"

def get_storage_info():
    try:
        service = get_drive_service()
        if not service:
            return "Could not connect to Google Drive Sir!"

        about = service.about().get(fields="storageQuota").execute()
        quota = about['storageQuota']

        total = int(quota['limit']) / (1024**3)
        used = int(quota['usage']) / (1024**3)
        free = total - used

        return f"Google Drive storage Sir! Total: {round(total, 1)}GB, Used: {round(used, 1)}GB, Free: {round(free, 1)}GB!"

    except Exception as e:
        return f"Drive storage error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Google Drive...")
    print(list_recent_files())
    print(get_storage_info())