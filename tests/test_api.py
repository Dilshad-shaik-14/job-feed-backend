from fastapi.testclient import TestClient
from jobfeed.api import app

client = TestClient(app)


def test_search_jobs_by_city_and_role():
    response = client.get("/jobs?city=Pune&q=analyst")

    assert response.status_code == 200

    jobs = response.json()

    assert len(jobs) == 1
    assert jobs[0]["title"] == "Data Analyst"
    assert jobs[0]["city"] == "Pune"


def test_search_jobs_by_city():
    response = client.get("/jobs?city=Bangalore")

    assert response.status_code == 200

    jobs = response.json()

    assert all(job["city"] == "Bengaluru" for job in jobs)


def test_search_includes_experienced_jobs():
    response = client.get("/jobs?fresher_only=false")

    assert response.status_code == 200

    jobs = response.json()

    assert len(jobs) == 300