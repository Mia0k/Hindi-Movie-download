# Hindi-Movie-download and watch (Python app)

This repository now contains a small Flask app that serves a movie showcase and can pull movie data from a GitHub repository.

## What I added DD

- `app.py` — Flask application that fetches `movies.json` from a GitHub repo or uses a built-in sample
- `templates/index.html` — Jinja2 template
- `static/styles.css` — styling
- `movies.json` — example data at the repo root
- `requirements.txt` — Python dependencies

## Run locally

1. Create and activate a virtual environment (recommended):

   python3 -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate    # Windows (PowerShell)

2. Install dependencies:

   pip install -r requirements.txt

3. Run the app:

   python app.py

4. Open the app in your browser:

   - Default (sample data): http://127.0.0.1:5000/
   - Use a GitHub repo (looks for movies.json in root of repo):
     http://127.0.0.1:5000/?repo=https://github.com/Mia0k/Hindi-Movie-download

   - Or point directly to a raw JSON file:
     http://127.0.0.1:5000/?raw=https://raw.githubusercontent.com/OWNER/REPO/main/movies.json

## movies.json format

An array of objects, each with:

- title: string
- director: string
- year: number
- description: string

Example:

```
[
  {"title": "3 Idiots", "director": "Rajkumar Hirani", "year": 2009, "description": "..."}
]
```

## Notes

- GitHub Pages cannot run Python apps — this app runs locally or on any server that supports Python (Heroku, Render, Fly, etc.).
- If you want, I can help deploy this to a free host or convert it into a static site generator that builds HTML from a repo's movies.json file.
