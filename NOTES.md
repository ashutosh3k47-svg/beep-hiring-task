# NOTES

## What broke
1. `normalize_city` did case-sensitive dict lookup — "Bangalore" and "PUNE" missed aliases. Fixed with `.lower()` on the key.
2. `min_years` returned `nums[-1]` (last/highest number) instead of `nums[0]` (first/lowest). "0-2 yrs" returned 2, not 0.
3. `dedupe` built the dedup key from raw strings — case differences ("DATA ANALYST" vs "Data Analyst") and URL tracking params (`?utm_source=feed`) caused duplicates to slip through. Fixed by lowercasing all key fields and stripping query strings from URLs.

## What was added
- `search(jobs, city, role_contains, fresher_only)` in `jobfeed/feed.py` — filters by city, title substring, and fresher flag; sorted newest-first by `posted_date`.
- `app.py` — minimal Flask server exposing `GET /jobs?city=Pune&q=analyst`.

## What was thrown away
- Nothing removed; `_strip_url` helper added as a private utility.
