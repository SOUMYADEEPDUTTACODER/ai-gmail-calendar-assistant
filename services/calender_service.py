from googleapiclient.discovery import build
from auth.oauth import get_credentials
from datetime import datetime

def get_calendar_service():
    creds = get_credentials()
    return build("calendar", "v3", credentials=creds)

def list_events(time_min, time_max):
    service = get_calendar_service()
    events = service.events().list(
        calendarId="primary",
        timeMin=time_min,
        timeMax=time_max,
        singleEvents=True,
        orderBy="startTime",
    ).execute()
    return events.get("items", [])

def create_event(start, end, summary):
    service = get_calendar_service()

    event = {
        "summary": summary,
        "start": {"dateTime": start, "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": end, "timeZone": "Asia/Kolkata"},
    }

    return service.events().insert(
        calendarId="primary", body=event
    ).execute()