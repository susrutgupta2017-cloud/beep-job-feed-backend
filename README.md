# Fresher Job Feed — Beep Backend Engineering Assignment

## Project Overview

A Python-based job feed API developed for the Beep Engineering Hiring Assignment using 325 fictional job postings.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pytest
- GitHub
- Render

## Features

- City name normalization
- Minimum experience calculation
- Duplicate job detection
- Case-insensitive job search
- City-based filtering
- Fresher eligibility filtering
- Newest-first sorting
- REST API with interactive documentation

## Installation

Clone or download this repository and open the project folder in a terminal.

Install dependencies:

`python -m pip install -r requirements-dev.txt`

Run the tests:

`python -m pytest -q`

Start the API:

`python -m uvicorn main:app --reload`

Local API documentation:

http://127.0.0.1:8000/docs

## Testing Results

- All three original bugs fixed.
- Original tests preserved.
- Six local tests passed.
- Live API endpoints successfully verified.
- Recruitment team's hidden tests remain unverified.

## Live Deployment

- **Live API:** https://beep-job-feed-backend-211o.onrender.com
- **API Documentation:** https://beep-job-feed-backend-211o.onrender.com/docs
- **All Fresher Jobs:** https://beep-job-feed-backend-211o.onrender.com/jobs
- **Search Example:** https://beep-job-feed-backend-211o.onrender.com/jobs?city=Pune&q=analyst

The application is hosted on Render's free plan. Initial requests may take longer after inactivity.

## Documentation

- ISSUE.md — Original project issues
- NOTES.md — Summary of fixes and improvements
- AI_USAGE.md — AI assistance and prompts

## AI Disclosure

ChatGPT assisted with debugging, code generation, testing, documentation and deployment guidance. Local testing, GitHub publication, Render deployment and browser verification were performed by the candidate.

## Submitted By

Susrut Gupta

Beep Engineering Hiring Assignment — Backend Track
