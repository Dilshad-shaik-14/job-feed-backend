# Job Feed API

A lightweight job feed backend built with Python and FastAPI. It cleans and normalizes job listings, identifies fresher-friendly opportunities, removes duplicate postings, and provides searchable job listings through a REST API.

## Features

- **City Normalization:** Handles inconsistent city capitalization and common aliases, such as Bangalore and Bengaluru.
- **Experience Parsing:** Extracts the minimum accepted years of experience from ranges such as `0-2 yrs` and `1-3 years`.
- **Fresher Filtering:** Identifies jobs accepting candidates with zero or one year of experience.
- **Duplicate Removal:** Removes duplicate listings using normalized company names, job titles, cities, and cleaned URLs.
- **URL Cleaning:** Removes UTM tracking parameters before comparing job URLs.
- **Job Search:** Supports optional city and job-title keyword filtering.
- **Date Sorting:** Returns the newest job postings first.
- **REST API:** Exposes job search functionality through a FastAPI endpoint.

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pytest
- HTTPX

## Project Structure

```text
job-feed-starter/
│
├── data/
│   └── jobs.json
│
├── jobfeed/
│   ├── __init__.py
│   ├── feed.py
│   └── api.py
│
├── tests/
│   ├── test_feed.py
│   └── test_api.py
│
├── NOTES.md
├── requirements.txt
├── ISSUE.md
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd job-feed-starter
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the API

From the project root:

```bash
python -m uvicorn jobfeed.api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

Interactive API documentation is available through FastAPI's Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### GET /jobs

Returns job listings with optional filtering.

**Query Parameters**

| Parameter | Type | Default | Description |
|---|---|---|---|
| city | String | None | Filter jobs by city |
| q | String | None | Search within job titles |
| fresher_only | Boolean | true | Return only fresher-friendly jobs |

### Example Requests

**1. Retrieve all fresher-friendly jobs**

```http
GET /jobs
```

**2. Filter jobs by city**

```http
GET /jobs?city=Pune
```

**3. Search by job title**

```http
GET /jobs?q=analyst
```

**4. Combine city and role filters**

```http
GET /jobs?city=Pune&q=analyst
```

**5. Include experienced job listings**

```http
GET /jobs?fresher_only=false
```

### Example Response

Request:

```http
GET /jobs?city=Pune&q=analyst
```

Response:

```json
[
  {
    "id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune",
    "experience": "0-2 yrs",
    "posted_on": "2026-11-13",
    "url": "https://jobs.example.com/156"
  }
]
```

Results are returned as JSON and sorted by posting date in descending order.

## Running Tests

Run the complete test suite from the project root:

```bash
python -m pytest -v
```

The tests cover:

- Case-insensitive city alias normalization.
- Minimum experience extraction from experience ranges.
- Duplicate detection with case differences and tracking parameters.
- API filtering by city and job title.
- Inclusion of experienced jobs when fresher filtering is disabled.

## Design Decisions

- Business logic is separated from HTTP routing to keep the application modular and reusable.
- City normalization is applied consistently to both job listings and search inputs.
- Optional filters are applied independently, allowing users to combine or omit search criteria.
- Fresher filtering is enabled by default but can be disabled through an API query parameter.
- ISO-formatted posting dates allow chronological sorting using descending string order.

## Future Improvements

- Add pagination for large job datasets.
- Introduce more comprehensive URL canonicalization.
- Add input validation and structured error handling.
- Support additional search fields such as company name and experience level.

## License

This project was developed as part of a backend engineering assignment.