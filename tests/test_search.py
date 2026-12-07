"""Additional tests for the new Backend feature; original tests are unchanged."""
from copy import deepcopy
import pytest
from jobfeed.feed import search, dedupe, load


def test_search_filters_and_order():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01"},
        {"company": "B", "title": "Business Analyst", "city": "Pune", "experience": "1-3 years", "posted_on": "2026-11-03"},
        {"company": "C", "title": "Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-04"},
        {"company": "D", "title": "Developer", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-05"},
        {"company": "E", "title": "Analyst", "city": "Delhi", "experience": "Internship", "posted_on": "2026-11-06"},
    ]
    original = deepcopy(jobs)
    assert [j["company"] for j in search(jobs, " pune ", "ANALYST")] == ["B", "A"]
    assert [j["company"] for j in search(jobs, "Pune", "analyst", False)] == ["C", "B", "A"]
    assert search(jobs, "new delhi")[0]["city"] == "New Delhi"
    assert search(jobs, "unknown") == []
    assert jobs == original


def test_dedupe_city_aliases_and_company_case():
    a = {"company": "Acme", "title": "Analyst", "city": "Bangalore"}
    b = {"company": "acme", "title": "ANALYST", "city": "Bengaluru"}
    assert dedupe([a, b]) == [a]


def test_jobs_api():
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient
    from main import app

    client = TestClient(app)
    for params in ({}, {"city": "Pune", "q": "analyst"}, {"fresher_only": False}, {"city": "unknown"}):
        response = client.get("/jobs", params=params)
        assert response.status_code == 200
        expected = search(load(), city=params.get("city"), role_contains=params.get("q"), fresher_only=params.get("fresher_only", True))
        assert response.json() == expected
    assert client.get("/docs").status_code == 200
    assert client.get("/jobs?fresher_only=invalid").status_code == 422
