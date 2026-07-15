# Sentinel AI — Phishing Detector

An explainable phishing analysis assistant for emails, SMS, and chat messages. It uses deterministic security checks plus optional Gemini 2.5 Flash enrichment.

## Run locally

Backend:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Optionally add GEMINI_API_KEY to .env
uvicorn main:app --reload --port 8000
```

Frontend:
```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL, normally `http://localhost:5173`.

Without a Gemini key the app remains fully usable with a transparent local detector. With the key, Gemini enriches explanations, red flags, tips, and recommended actions while the visible risk-score breakdown remains auditable.
