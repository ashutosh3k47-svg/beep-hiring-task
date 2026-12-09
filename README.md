# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Live URLs

- **Frontend:** https://beep-hiring-task.netlify.app
- **API:** https://beep-hiring-task-production-53c02662.up.railway.app/jobs?city=Pune&q=analyst

## Run locally

```bash
pip install flask pytest
python app.py          # API at http://localhost:5000/jobs
python -m pytest -q    # all 3 tests pass
```
