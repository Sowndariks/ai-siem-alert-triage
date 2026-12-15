# AI SIEM Alert Triage

A beginner Python project that uses Google's Gemini AI to summarize security alerts and rank them by severity, like the first pass a SOC analyst does.

## What it does
- Reads sample security alerts from `alerts.txt`
- Sends each alert to Gemini, which returns a short summary, a severity (Low, Medium, High, Critical), and the source IP
- Turns each severity into a score and sorts the alerts, most serious first
- Skips a reply that comes back in the wrong format instead of crashing

## How it works
1. `alerts.txt` holds the alerts, separated by `---`
2. A prompt tells Gemini to reply in a fixed format, so the code can pick out each part
3. The code splits the reply into lines and removes the labels
4. A lookup table turns severity into a number, and the list is sorted

## Run it
1. Install the packages: `pip install google-genai python-dotenv`
2. Get a free Gemini API key from Google AI Studio
3. Create a `.env` file containing `GEMINI_API_KEY=your_key`
4. Run `python triage.py`

## What I learned
- How an API key works, and why it lives in a separate `.env` file
- How to control an AI's output format with a prompt
- AI can guess details that are not in the alert, so a person must check its answers

## Limitations
- Uses fake sample alerts, not a real SIEM
- The AI's severity is a suggestion, not a verified decision
