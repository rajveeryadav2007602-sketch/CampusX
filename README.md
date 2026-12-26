# CampusX Study Hub

A Flask study hub for course notes, programs, questions, and student tasks.

## Run locally

Install the dependencies and start the app:

```powershell
python -m pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000.

## Deploy

This repository includes a Render Blueprint in `render.yaml`. In Render, create a new Blueprint from this public GitHub repository and deploy the `campusx-study-hub` web service.

The free Render plan sleeps after inactivity and resets its local files when it restarts. Student accounts are stored in a local SQLite database, so account data is temporary on that plan.
