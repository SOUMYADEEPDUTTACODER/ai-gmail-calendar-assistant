from llm.groq_client import ask_llm

def generate_reply(email_text: str, tone="Professional"):

    prompt = f"""
    Write a {tone} reply to this email.The reply should be informative and concise.

    Email:
    {email_text}
    """

    return ask_llm(prompt)