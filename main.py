"""HTTP API for the job feed. Start with: python -m uvicorn main:app"""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed API", version="1.0.0")
DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"


@app.get("/")
def home():
    return {"message": "Fresher Job Feed API", "docs": "/docs", "jobs": "/jobs"}


@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None,
             fresher_only: bool = True):
    return search(load(DATA_PATH), city=city, role_contains=q, fresher_only=fresher_only)
