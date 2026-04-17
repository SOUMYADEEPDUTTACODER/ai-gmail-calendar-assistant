from llm.groq_client import ask_llm
import json


def extract_meeting_details(email_text: str):
    prompt = f"""
    Extract meeting details.

    Return JSON only:

    {{
      "title": "",
      "date": "",
      "time": "",
      "duration_minutes": 60
    }}

    Email:
    {email_text}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {}
