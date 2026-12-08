from fastapi import FastAPI
from pathlib import Path
from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

app = FastAPI()
@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    jobs = load(DATA_PATH)

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return results