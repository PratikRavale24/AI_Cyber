"""Transparent phishing signals used for scoring and offline fallback."""
import re

SIGNALS = [
    ("Payment request", 30, r"\b(pay|payment|processing fee|registration fee|verification fee|upi|transfer|deposit|rs\.?|inr|₹)\b", "It asks for money or a fee."),
    ("Urgency / pressure", 20, r"\b(immediately|act now|limited time|within \d+ (minutes?|hours?)|today|urgent|expires?|deadline|hurry)\b", "It pressures you to act quickly."),
    ("Suspicious link", 25, r"(?:https?://|www\.)[^\s]+|\b(bit\.ly|tinyurl\.com|[\w-]+\.xyz)\b", "It contains a link that should be independently verified."),
    ("Sensitive information", 20, r"\b(password|otp|pin|aadhaar|aadhar|pan|bank details|cvv|card number)\b", "It requests sensitive personal or financial information."),
    ("Authority impersonation", 15, r"\b(government|university|placement cell|scholarship office|income tax|bank|police|college administration)\b", "It invokes an authority to build trust."),
    ("Reward language", 10, r"\b(congratulations|winner|free laptop|guaranteed placement|100% scholarship|approved|prize|reward)\b", "It uses a tempting reward or offer."),
    ("Generic greeting", 5, r"\b(dear student|dear user|dear candidate|dear customer)\b", "It uses a generic greeting."),
]

def classify(score):
    return "Safe" if score <= 30 else "Suspicious" if score <= 60 else "High Risk"

def analyze_locally(message):
    flags, breakdown, highlights, score = [], [], [], 0
    for label, points, pattern, reason in SIGNALS:
        matches = re.findall(pattern, message, flags=re.IGNORECASE)
        if matches:
            score += points; flags.append(label)
            breakdown.append({"label": label, "points": points, "reason": reason})
            highlights.extend([m if isinstance(m, str) else next((x for x in m if x), "") for m in matches])
    score = min(score, 100)
    explanation = ("This message contains " + ", ".join(x.lower() for x in flags) + ". These are common social-engineering signals, so verify it outside the message before responding.") if flags else "No strong phishing signals were detected. This does not prove it is legitimate—verify unexpected requests through an official channel."
    action = "Do not click the link or pay anything. Verify the offer using the organisation's official website or phone number." if score > 30 else "Stay cautious: verify the sender and unexpected requests through an official channel."
    return {"risk_score": score, "classification": classify(score), "red_flags": flags or ["No strong indicators detected"], "highlight_words": list(dict.fromkeys(x for x in highlights if x)), "explanation": explanation, "recommended_action": action, "cyber_tip": "Legitimate universities and banks do not ask for OTPs, PINs, or verification fees through an unexpected message.", "breakdown": breakdown, "source": "Local security analysis"}
