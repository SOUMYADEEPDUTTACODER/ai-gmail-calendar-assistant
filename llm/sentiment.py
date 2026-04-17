from llm.groq_client import ask_llm
import json

def analyze_sentiment(email_text: str):

    prompt = f"""
    Detect sentiment of this email.

    Options:
    Positive
    Neutral
    Negative
    Angry
    Urgent
    informative
    Task need to be done

    Return JSON only:

    {{
        "sentiment": ""
    }}

    Email:
    {email_text}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"sentiment": "Unknown"}