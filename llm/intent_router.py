from llm.groq_client import ask_llm
import json

def detect_intent(prompt_text: str):

    prompt = f"""
    Detect user intent.

    Options:
    summarize_email
    schedule_meeting
    draft_reply
    classify_email
    analyze_sentiment
    search_email

    Return JSON only:

    {{
        "intent": ""
    }}

    User Request:
    {prompt_text}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"intent": "unknown"}