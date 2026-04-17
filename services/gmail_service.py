from googleapiclient.discovery import build
from auth.oauth import get_credentials

def get_gmail_service():
    creds = get_credentials()
    return build("gmail", "v1", credentials=creds)

def search_emails(query):
    service = get_gmail_service()
    results = service.users().messages().list(userId="me", q=query).execute()
    return results.get("messages", [])

def read_email(message_id):
    service = get_gmail_service()
    message = service.users().messages().get(
        userId="me", id=message_id, format="full"
    ).execute()
    return message

def send_email(to, subject, body):
    import base64
    from email.mime.text import MIMEText

    service = get_gmail_service()

    message = MIMEText(body)
    message["to"] = to
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    return service.users().messages().send(
        userId="me", body={"raw": raw}
    ).execute()