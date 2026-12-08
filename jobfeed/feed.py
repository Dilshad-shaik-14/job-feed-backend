"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""

    def clean_url(url):
        parts = urlsplit(url)
        params = parse_qsl(parts.query)
        filtered_params = [(key,val) for key,val in params if not key.lower().startswith("utm_")]
        return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(filtered_params), parts.fragment   ))
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
            clean_url(j["url"])
            )

        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):

    if fresher_only:
        result = fresher_feed(jobs)
    else:
        result = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    
    if city:
        normalized_city = normalize_city(city).lower()
        result = [
            job for job in result
            if job["city"].lower() == normalized_city
        ]

    
    if role_contains:
        normalized_role = re.sub(
            r"[_\s]+", " ", role_contains.strip().lower()
        )

        result = [
            job for job in result
            if normalized_role in re.sub(
                r"[_\s]+", " ", job["title"].strip().lower()
            )
        ]

    
    result.sort(
        key=lambda job: job["posted_on"],
        reverse=True
    )

    return result
