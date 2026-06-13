import os
import sys
sys.path.append("E:/JARVIS")
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import datetime

SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

CREDENTIALS_FILE = "E:/JARVIS/config/credentials.json"
TOKEN_FILE = "E:/JARVIS/config/calendar_token.json"

def get_calendar_service():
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
                    success_message="JARVIS Calendar connected Sir! Close this tab!"
                )

            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())

        service = build('calendar', 'v3', credentials=creds)
        return service

    except Exception as e:
        print(f"Calendar service error: {str(e)}")
        return None

def get_today_events():
    try:
        service = get_calendar_service()
        if not service:
            return "Could not connect to Google Calendar Sir!"

        # Get today's events
        now = datetime.datetime.now(datetime.UTC)
        start = now.replace(hour=0, minute=0, second=0).isoformat() + 'Z'
        end = now.replace(hour=23, minute=59, second=59).isoformat() + 'Z'

        events_result = service.events().list(
            calendarId='primary',
            timeMin=start,
            timeMax=end,
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        events = events_result.get('items', [])

        if not events:
            return "No events scheduled for today Sir!"

        response = f"You have {len(events)} events today Sir! "
        for event in events:
            start_time = event['start'].get('dateTime', event['start'].get('date'))
            summary = event.get('summary', 'No title')
            if 'T' in start_time:
                time = datetime.datetime.fromisoformat(
                    start_time.replace('Z', '+00:00')
                ).strftime("%I:%M %p")
                response += f"{summary} at {time}. "
            else:
                response += f"{summary} all day. "

        return response

    except Exception as e:
        return f"Calendar error Sir! {str(e)}"

def get_upcoming_events():
    try:
        service = get_calendar_service()
        if not service:
            return "Could not connect to Google Calendar Sir!"

        now = datetime.datetime.now(datetime.UTC).isoformat() + 'Z'

        events_result = service.events().list(
            calendarId='primary',
            timeMin=now,
            maxResults=5,
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        events = events_result.get('items', [])

        if not events:
            return "No upcoming events Sir!"

        response = f"Here are your next {len(events)} events Sir! "
        for event in events:
            start_time = event['start'].get('dateTime', event['start'].get('date'))
            summary = event.get('summary', 'No title')
            if 'T' in start_time:
                dt = datetime.datetime.fromisoformat(
                    start_time.replace('Z', '+00:00')
                )
                time_str = dt.strftime("%B %d at %I:%M %p")
                response += f"{summary} on {time_str}. "
            else:
                response += f"{summary}. "

        return response

    except Exception as e:
        return f"Calendar error Sir! {str(e)}"

def get_tomorrow_events():
    try:
        service = get_calendar_service()
        if not service:
            return "Could not connect to Google Calendar Sir!"

        tomorrow = datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=1)
        start = tomorrow.replace(hour=0, minute=0, second=0).isoformat() + 'Z'
        end = tomorrow.replace(hour=23, minute=59, second=59).isoformat() + 'Z'

        events_result = service.events().list(
            calendarId='primary',
            timeMin=start,
            timeMax=end,
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        events = events_result.get('items', [])

        if not events:
            return "No events scheduled for tomorrow Sir!"

        response = f"You have {len(events)} events tomorrow Sir! "
        for event in events:
            start_time = event['start'].get('dateTime', event['start'].get('date'))
            summary = event.get('summary', 'No title')
            if 'T' in start_time:
                time = datetime.datetime.fromisoformat(
                    start_time.replace('Z', '+00:00')
                ).strftime("%I:%M %p")
                response += f"{summary} at {time}. "
            else:
                response += f"{summary} all day. "

        return response

    except Exception as e:
        return f"Calendar error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Google Calendar...")
    print(get_today_events())
    print(get_upcoming_events())
    print(get_tomorrow_events())