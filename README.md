# 🚨 Raksha — Real-Time AI Triage & Routing System for Emergency Distress Reports

## Problem
Emergency helplines in India (police, disaster response, women's helplines) get flooded with panicked, incomplete, multilingual distress messages. Human operators waste critical time figuring out severity, location, and which department to route each report to — a delay that costs lives during real emergencies like floods, fires, or accidents.

## Solution
Raksha is a multi-agent AI system that processes incoming distress messages in real time and automatically:
- Understands the message (any language — Hindi, English, or mixed)
- Classifies the type and severity of the emergency
- Cross-checks it against other recent reports from the same location to detect large-scale events
- Ranks and displays incidents on a live operator dashboard, prioritized by severity

This means human responders see a clear, prioritized, structured view instead of raw chaotic messages — enabling faster, smarter dispatch decisions.

## Architecture
Incoming Message

↓

[1] Intake Agent — reads and understands the raw message

↓

[2] Triage Agent — classifies category & severity (1-10), extracts location

↓

[3] Verification Agent — checks for correlated reports nearby (same location, last 1 hour)

↓

[4] Routing Agent — auto-escalates severity if multiple reports confirm the same event

↓

Live Operator Dashboard — incidents ranked by severity, color-coded

## Tech Stack
- **Frontend/Dashboard:** Streamlit
- **AI Engine:** Google Gemini API (`gemini-2.0-flash`)
- **Database:** SQLite
- **Language:** Python 3.11

## How to Run Locally

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd raksha
```

### 2. Create and activate a virtual environment
```bash
py -3.11 -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key
Create a `.env` file in the root folder:
GEMINI_API_KEY=your_gemini_api_key_here
Get a free key at [aistudio.google.com](https://aistudio.google.com).

### 5. Run the app
```bash
streamlit run app.py
```

## Demo

Submit these sample messages to see triage + correlation in action:

1. `Madam meri building mein paani bhar gaya hai, log phase gaye hain, Sector 12 Noida`
2. `Sector 12 Noida mein paani ka level badh raha hai, ambulance nahi aa pa rahi`

Submitting the second message (same location) automatically escalates severity — demonstrating real-time correlation between independent reports.


## Future Scope
- Live voice/call integration (real distress calls, not just text)
- GPS-based correlation instead of text-extracted location
- Direct dispatch integration with police/fire/disaster department APIs
- Multi-channel intake (WhatsApp, SMS, IVR)
- Historical incident memory for pattern detection across regions
