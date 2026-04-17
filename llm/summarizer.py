from llm.groq_client import ask_llm
import json

def summarize_email(email_text: str):

    prompt = f"""
    Summarize this email in 5 bullet points.The summary should be informative and concise.

    Email:
    {email_text}
    """

    return ask_llm(prompt)