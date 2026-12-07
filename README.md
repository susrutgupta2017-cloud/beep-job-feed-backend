# Fresher Job Feed — Beep Backend Track

A small Python API that cleans and searches 325 fictional job postings. The default feed contains jobs accepting zero or one year of experience.

## Run locally

Use Python 3.10 or newer. Open a terminal in the project root (the folder containing `main.py`).

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## API examples

- `GET /jobs` — all fresher jobs.
- `GET /jobs?city=Pune&q=analyst` — fresher analyst jobs in Pune.
- `GET /jobs?city=Bangalore` — matches Bengaluru, including city aliases.
- `GET /jobs?fresher_only=false` — include experienced roles.

Responses are JSON arrays, sorted by `posted_on` from newest to oldest. City and role matching ignore case. Duplicates are identified by normalized company, title and city; the first occurrence is retained. Blank filters are ignored. No matches return an empty array.

## Tests

The three original tests remain unchanged. Additional tests cover search, sorting, city aliases, input preservation, and the HTTP API. Run `python -m pytest -q`.

## Deployment (optional)

Use a Python web service with the repository root as the working directory. Build command: `pip install -r requirements.txt`. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT` (for a provider that supplies the PORT environment variable). After deploying, verify `/docs` and `/jobs?city=Pune&q=analyst`. Public deployment has not been verified.

See `ISSUE.md` for the original brief, `NOTES.md` for the changes, and `AI_USAGE.md` for the AI assistance disclosure. All job data is fictional.
