# Gmail + Calendar AI Assistant (MCP Server)

A Python-based MCP server that connects Gmail, Google Calendar, and LLM-powered utilities into a single assistant backend.

It exposes tools for:
- searching, reading, and sending emails
- listing and creating calendar events
- summarizing/classifying emails and generating replies
- extracting meeting details, parsing natural dates, and intent detection

The server is built with `FastMCP` and runs over `stdio`, which makes it suitable for Cursor MCP integration.

---

## Features

- Gmail integration via Google APIs
  - Search emails with a Gmail query
  - Read a full email by ID
  - Send an email
- Google Calendar integration
  - List events in a time range
  - Create events in the primary calendar
- LLM intelligence layer (Groq)
  - Email summary (bullet points)
  - Category classification
  - Sentiment detection
  - Reply drafting with tone
  - Meeting details extraction (JSON)
  - Natural language date/time parsing
  - User intent detection

---

## Project Structure

```text
gmail-calender/
├─ server.py                      # MCP server entrypoint and tool registration
├─ config.py                      # scopes and credential/token paths
├─ requirements.txt
├─ .env                           # local environment variables (not committed)
├─ credentials/
│  ├─ credentials.json            # Google OAuth client secret
│  └─ token.json                  # generated OAuth token after sign-in
├─ auth/
│  └─ oauth.py                    # Google OAuth flow + token refresh
├─ services/
│  ├─ gmail_service.py            # direct Gmail API calls
│  └─ calender_service.py         # direct Calendar API calls
├─ tools/
│  ├─ gmail_tools.py              # wrappers used by MCP tools
│  └─ calender_tools.py           # wrappers used by MCP tools
└─ llm/
   ├─ groq_client.py              # Groq client and model config
   ├─ summarizer.py
   ├─ classifier.py
   ├─ sentiment.py
   ├─ reply_generator.py
   ├─ meeting_extractor.py
   ├─ datetime_extractor.py
   └─ intent_router.py
```

> Note: The folder/file naming uses `calender` (spelling as present in code), not `calendar`.

---

## Prerequisites

- Python 3.10+ (3.11 recommended)
- A Google Cloud project with Gmail + Calendar API enabled
- OAuth client credentials JSON downloaded from Google Cloud Console
- A Groq API key

---

## Setup

### 1) Clone and enter the project

```bash
git clone <your-repo-url>
cd gmail-calender
```

### 2) Create virtual environment (recommended)

Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Add environment variables

Create `.env` in project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5) Add Google OAuth credentials

- Create directory if missing: `credentials/`
- Place your Google OAuth client file at:
  - `credentials/credentials.json`

`credentials/token.json` will be generated automatically after first successful OAuth login.

---

## Google OAuth and Permissions

The app uses these scopes (from `config.py`):
- `https://www.googleapis.com/auth/gmail.readonly`
- `https://www.googleapis.com/auth/gmail.send`
- `https://www.googleapis.com/auth/calendar`

On first run, a browser window opens for consent. After approval:
- access/refresh token is stored in `credentials/token.json`
- future runs auto-refresh token when possible

---

## Run the MCP Server

```bash
python server.py
```

Expected startup logs:
- `✅ Tools registered: 12`
- `🚀 MCP Server Starting...`

The server uses:
- `FastMCP("gmail-calendar-ai-assistant")`
- `mcp.run(transport="stdio")`

---

## Registered MCP Tools

The server explicitly registers these 12 tools:

1. `gmail_search_emails_tool(query: str)`
2. `gmail_read_email_tool(email_id: str)`
3. `gmail_send_email_tool(to: str, subject: str, body: str)`
4. `calendar_list_events_tool(time_min: str, time_max: str)`
5. `calendar_create_event_tool(start: str, end: str, title: str)`
6. `summarize_email_tool(email_text: str)`
7. `classify_email_tool(email_text: str)`
8. `analyze_sentiment_tool(email_text: str)`
9. `generate_reply_tool(email_text: str, tone: str = "Professional")`
10. `extract_meeting_details_tool(email_text: str)`
11. `parse_natural_datetime_tool(natural_text: str)`
12. `detect_intent_tool(user_prompt: str)`

---

## Tool Behavior Notes

- Gmail search returns message metadata list (`id`, `threadId`, etc.).
- Gmail read returns full message payload (`format="full"`).
- Calendar create uses timezone `Asia/Kolkata`.
- Several LLM tools expect/return JSON and include fallback defaults when parsing fails.

---

## Example Usage Ideas

- "Find emails from Amazon last week"
  - call `gmail_search_emails_tool("from:amazon newer_than:7d")`
- "Read this email and summarize it"
  - call `gmail_read_email_tool(...)` then `summarize_email_tool(...)`
- "Create a meeting tomorrow 4 PM for 1 hour"
  - `parse_natural_datetime_tool(...)` + `calendar_create_event_tool(...)`

---

## Troubleshooting

### 1) `Tools registered` is shown, but MCP client cannot see tools

- Ensure the MCP process is healthy in your client (Cursor MCP settings).
- Restart the MCP server after config changes.
- Confirm client is pointing to this exact project path and Python environment.

### 2) Gmail auth errors (`JSONDecodeError` for token file)

- `credentials/token.json` may be empty/corrupt.
- Delete it and run server/auth flow again.

### 3) Groq model decommissioned / invalid model error

- Update `MODEL` in `llm/groq_client.py` to a currently supported Groq model.
- Keep `GROQ_API_KEY` valid in `.env`.

### 4) `ModuleNotFoundError` for Google APIs

- Install dependencies in the same Python environment used to run `server.py`:
  - `pip install -r requirements.txt`

### 5) OAuth consent screen issues

- Make sure Gmail and Calendar APIs are enabled in Google Cloud.
- Verify redirect URI and app type are configured correctly for installed app flow.

---

## Security Notes

- Never commit:
  - `.env`
  - `credentials/token.json`
  - `credentials/credentials.json`
- Use your `.gitignore` to prevent accidental secret leakage.
- Revoke tokens from Google account security page if compromised.

---

## Roadmap (Suggested)

- Add robust HTML-to-text normalization for email body extraction.
- Add schema validation for JSON outputs from LLM tools.
- Add retries and better error handling around API calls.
- Add unit tests for service and LLM modules.
- Add Docker support for reproducible local runtime.

---

## License

Add your preferred license (MIT/Apache-2.0/etc.) before publishing.
