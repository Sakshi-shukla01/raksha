import streamlit as st
import google.generativeai as genai
import sqlite3
import json
import os
from datetime import datetime
from dotenv import load_dotenv

# ---- SETUP ----
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

conn = sqlite3.connect("raksha.db", check_same_thread=False)
conn.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    raw_input TEXT,
    summary TEXT,
    category TEXT,
    severity INTEGER,
    location TEXT,
    timestamp TEXT
)
""")
conn.commit()

st.set_page_config(page_title="Raksha - Live Emergency Dashboard", layout="wide")
st.title("🚨 Raksha — Real-Time Emergency Triage Dashboard")

# ---- AGENT 1+2: Intake + Triage (combined in one prompt for simplicity) ----
def triage_message(raw_text):
    prompt = f"""
    You are an emergency triage AI. A distress message was received (may be in Hindi, English, or mixed).
    Message: "{raw_text}"

    Respond ONLY in this JSON format, nothing else:
    {{
      "summary": "short clear English summary of what happened",
      "category": "medical / fire / crime / disaster / harassment / other",
      "severity": 1-10 (10 = life threatening, immediate),
      "location": "extracted location if mentioned, else 'unknown'"
    }}
    """
    response = model.generate_content(prompt)
    text = response.text.strip().replace("```json", "").replace("```", "")
    return json.loads(text)

# ---- AGENT 3: Verification (simple correlation check) ----
def check_correlation(location):
    if location == "unknown":
        return 0
    cursor = conn.execute(
        "SELECT COUNT(*) FROM incidents WHERE location = ? AND timestamp > datetime('now', '-1 hour')",
        (location,)
    )
    return cursor.fetchone()[0]

# ---- INPUT SECTION (simulates incoming distress messages) ----
st.subheader("📩 Simulate Incoming Report")
raw_text = st.text_area("Paste a distress message (any language):", height=100,
                          placeholder="e.g. Madam meri building mein paani bhar gaya hai, log phase gaye hain, Sector 12 Noida")

if st.button("Submit Report"):
    with st.spinner("Triaging in real time..."):
        result = triage_message(raw_text)
        correlated = check_correlation(result["location"])
        if correlated > 0:
            result["severity"] = min(10, result["severity"] + 2)  # bump severity if multiple reports

        conn.execute(
            "INSERT INTO incidents (raw_input, summary, category, severity, location, timestamp) VALUES (?,?,?,?,?,?)",
            (raw_text, result["summary"], result["category"], result["severity"], result["location"], datetime.now().isoformat())
        )
        conn.commit()
        st.success("Report processed and added to dashboard ↓")

# ---- AGENT 4: Routing / Dashboard ----
st.subheader("📊 Live Incident Dashboard (ranked by severity)")
rows = conn.execute("SELECT summary, category, severity, location, timestamp FROM incidents ORDER BY severity DESC").fetchall()

for r in rows:
    summary, category, severity, location, timestamp = r
    color = "🔴" if severity >= 8 else "🟠" if severity >= 5 else "🟢"
    st.markdown(f"""
    {color} **Severity {severity}/10** — *{category.upper()}*
    📍 {location} | 🕒 {timestamp[:16]}
    > {summary}
    ---
    """)