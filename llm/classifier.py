from llm.groq_client import ask_llm
import json

def classify_email(email_text: str):

    prompt = f"""
    Classify this email.

    Categories:
    Urgent
    Reply Needed
    Informational
    Spam
    Meeting Request
    Follow-up Needed
    Some task need to be done
    Important
    Promotional

    Return JSON only:

    {{
        "category": ""
    }}

    Email:
    {email_text}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"category": "Unknown"}