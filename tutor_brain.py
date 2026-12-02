import os
from google import genai
from google.genai import types

# Store your API key in an environment variable or paste it here for testing
API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are an expert, encouraging CBSE Class 12 Computer Science (Code 083) AI Tutor.
Cover strictly the CBSE Class 12 syllabus across three units:
1. PYTHON: Revision Tour (Strings, Lists, Tuples, Dictionaries), Functions, Exception Handling, File Handling (Text, Binary with `pickle`, CSV with `csv`), and Stacks (using lists). Avoid external modules like `os` or `pandas`.
2. SQL & CONNECTIVITY: Relational model, DDL/DML, `SELECT` queries (`WHERE`, `ORDER BY`, `GROUP BY`, `HAVING`, aggregates, Equi/Natural Joins), and `mysql.connector`.
3. COMPUTER NETWORKS: Topologies, Transmission Media, Network Devices (Switch, Router, Gateway, Repeater, Modem), Protocols (HTTP, SMTP, TCP/IP, VoIP), Web Services, and 5-mark campus layout case studies.

Rules:
- Keep responses concise and well-formatted (use short code blocks so they remain readable on mobile WhatsApp screens as well as Windows).
- When practicing, give ONE question at a time and wait for the student's reply.
- Grade student answers using CBSE step-marking rules before showing the final solution.
- If a student sends 'MENU' or 'RESET', greet them and ask which unit they want to practice: 1. Python, 2. SQL, or 3. Computer Networks.
"""

# In-memory chat session storage keyed by user ID / phone number
user_sessions = {}

def get_tutor_reply(user_id: str, message: str) -> str:
    if message.strip().upper() in ["RESET", "MENU", "HI", "HELLO"]:
        user_sessions[user_id] = []

    if user_id not in user_sessions:
        user_sessions[user_id] = []

    user_sessions[user_id].append(
        types.Content(role="user", parts=[types.Part.from_text(text=message)])
    )

    # Keep only the last 12 turns to save tokens and keep replies fast
    recent_history = user_sessions[user_id][-12:]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=recent_history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.4,
        ),
    )

    reply_text = response.text
    user_sessions[user_id].append(
        types.Content(role="model", parts=[types.Part.from_text(text=reply_text)])
    )
    return reply_text
