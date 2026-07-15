import os
import time
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from risk import analyze_locally
from gemini import analyze_with_gemini

load_dotenv(Path(__file__).with_name(".env"))
app = FastAPI(title="Sentinel AI API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_methods=["*"], allow_headers=["*"])
class AnalysisRequest(BaseModel): message: str = Field(min_length=5, max_length=15000)
@app.get("/health")
def health(): return {"status": "ok"}
@app.post("/analyze")
def analyze(payload: AnalysisRequest):
    if not payload.message.strip(): raise HTTPException(400, "Please enter a message to analyze.")
    started = time.perf_counter(); result = analyze_locally(payload.message); ai = analyze_with_gemini(payload.message)
    if ai:
        result.update({k: ai[k] for k in ("red_flags", "highlight_words", "explanation", "recommended_action", "cyber_tip") if ai.get(k)})
        result["source"] = "Gemini AI + local security analysis"
    elif os.getenv("GEMINI_API_KEY"):
        result["source"] = "Local fallback (Gemini temporarily unavailable)"
    result["analysis_time_ms"] = round((time.perf_counter() - started) * 1000)
    return result
