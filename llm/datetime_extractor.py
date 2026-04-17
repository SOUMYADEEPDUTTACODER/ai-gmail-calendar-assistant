from llm.groq_client import ask_llm

def parse_natural_datetime(text: str):

    prompt = f"""
    Convert this to ISO datetime format.

    Timezone: Asia/Kolkata

    Example:
    Tomorrow 4 PM → 2026-03-15T16:00:00+05:30

    Input:
    {text}

    Output:
    """

    return ask_llm(prompt)