from services.gmail_service import (
    search_emails,
    read_email,
    send_email,
)

def gmail_search_emails(query: str):
    return search_emails(query)

def gmail_read_email(email_id: str):
    return read_email(email_id)

def gmail_send_email(to: str, subject: str, body: str):
    return send_email(to, subject, body)