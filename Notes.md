# Implementation Notes
- Fixed case-insensitive city alias normalization.
- Fixed experience range parsing to select the minimum accepted years.
- Made duplicate detection case-insensitive across company, title, and city.
- Removed UTM tracking parameters before comparing job URLs.
- Implemented `search()` with optional city and role filters.
- Added configurable fresher-only filtering, enabled by default.
- Sorted results by posting date, newest first.
- Exposed search through a FastAPI `GET /jobs` endpoint.
- Added API tests; all 6 tests pass. No original tests or required behaviour were discarded.