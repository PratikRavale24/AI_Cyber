"""Optional Gemini enrichment. Failures deliberately use the local analyzer."""
import json, os, re
from google import genai

PROMPT = '''You are a cybersecurity expert specializing in phishing detection. Analyze the message below. Return only valid JSON with exactly these keys: risk_score (number 0-100), classification (Safe, Suspicious, or High Risk), red_flags (array), highlight_words (array), explanation (string), recommended_action (string), cyber_tip (string). Do not use markdown.\n\nMESSAGE:\n'''

def analyze_with_gemini(message):
    key = os.getenv("GEMINI_API_KEY")
    if not key: return None
    try:
        # Gemini 2.5 Flash is unavailable for newly created API projects. Gemini 3.5
        # Flash is Google's currently recommended stable replacement.
        text = genai.Client(api_key=key).models.generate_content(model="gemini-3.5-flash", contents=PROMPT + message).text.strip()
        text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text).strip()
        data = json.loads(text)
        required = {"risk_score", "classification", "red_flags", "highlight_words", "explanation", "recommended_action", "cyber_tip"}
        return data if required.issubset(data) else None
    except Exception: return None
