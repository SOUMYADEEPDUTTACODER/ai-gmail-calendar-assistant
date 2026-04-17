from mcp.server.fastmcp import FastMCP
import sys
import os

# Ensure correct working directory (VERY IMPORTANT for Cursor)
sys.path.append(os.path.dirname(__file__))

# Gmail + Calendar services
from tools.gmail_tools import (
    gmail_search_emails,
    gmail_read_email,
    gmail_send_email,
)

from tools.calender_tools import (
    calendar_list_events,
    calendar_create_event,
)

# LLM Layer
from llm.summarizer import summarize_email
from llm.classifier import classify_email
from llm.sentiment import analyze_sentiment
from llm.reply_generator import generate_reply
from llm.meeting_extractor import extract_meeting_details
from llm.datetime_extractor import parse_natural_datetime
from llm.intent_router import detect_intent

# Initialize MCP
mcp = FastMCP("gmail-calendar-ai-assistant")

# -----------------------------
# 📧 Gmail Tools
# -----------------------------

def gmail_search_emails_tool(query: str):
    return gmail_search_emails(query)


def gmail_read_email_tool(email_id: str):
    return gmail_read_email(email_id)


def gmail_send_email_tool(to: str, subject: str, body: str):
    return gmail_send_email(to, subject, body)


# -----------------------------
# 📅 Calendar Tools
# -----------------------------

def calendar_list_events_tool(time_min: str, time_max: str):
    return calendar_list_events(time_min, time_max)


def calendar_create_event_tool(start: str, end: str, title: str):
    return calendar_create_event(start, end, title)


# -----------------------------
# 🧠 LLM Intelligence Tools
# -----------------------------

def summarize_email_tool(email_text: str):
    return summarize_email(email_text)


def classify_email_tool(email_text: str):
    return classify_email(email_text)


def analyze_sentiment_tool(email_text: str):
    return analyze_sentiment(email_text)


def generate_reply_tool(email_text: str, tone: str = "Professional"):
    return generate_reply(email_text, tone)


def extract_meeting_details_tool(email_text: str):
    return extract_meeting_details(email_text)


def parse_natural_datetime_tool(natural_text: str):
    return parse_natural_datetime(natural_text)


def detect_intent_tool(user_prompt: str):
    return detect_intent(user_prompt)


# Explicit registration (works across FastMCP versions)
for tool_fn in (
    gmail_search_emails_tool,
    gmail_read_email_tool,
    gmail_send_email_tool,
    calendar_list_events_tool,
    calendar_create_event_tool,
    summarize_email_tool,
    classify_email_tool,
    analyze_sentiment_tool,
    generate_reply_tool,
    extract_meeting_details_tool,
    parse_natural_datetime_tool,
    detect_intent_tool,
):
    mcp.tool()(tool_fn)

# Count from FastMCP tool manager when available
tool_manager = getattr(mcp, "_tool_manager", None)
if tool_manager is not None and hasattr(tool_manager, "_tools"):
    tool_count = len(tool_manager._tools)
else:
    tool_count = len(getattr(mcp, "_tools", {}))

print("✅ Tools registered:", tool_count)


# -----------------------------
# 🚀 ENTRY POINT (FIXED)
# -----------------------------

if __name__ == "__main__":
    print("🚀 MCP Server Starting...", flush=True)
    try:
        mcp.run(transport="stdio")   # 🔥 IMPORTANT FIX
    except Exception as e:
        print(f"❌ Server crashed: {e}", file=sys.stderr, flush=True)