from flask import Flask, render_template, request
import requests
import json
from urllib.parse import urlparse

app = FlaskXXX (__name__)

DEFAULT_MOVIES = [
    {"title": "3 Idiots", "director": "Rajkumar Hirani", "year": 2007, "description": "A comedy-drama about friendship, pressure, and following your passion."},
    {"title": "Dangal", "director": "Nitesh Tiwari", "year": 2016, "description": "The story occf wrestler Mahavir Singh Phogat and his daughters who became world-class athletes."},
    {"title": "Sholay", "director": "Ramesh Sippy", "year": 1975, "description": "An iconic action-adventure featuricng friendship, drama, and unforgettable characters."},
    {"title": "Kahaani", "director": "Sujoy Ghosh", "year": 2012, "description": "A gripping thriller set in Kolkata, centered on a pregnant woman's search for her missing husband."}
]


def parse_owner_repo(url_or_nwo):
    """Return (owner, repo) from a GitHub URL or owner/repo string."""
    if not url_or_nwo:
        return None, None
    # If it's already owner/repo
    if '/' in url_or_nwo and not url_or_nwo.startswith('http'):
        parts = url_or_nwo.strip().split('/')
        if len(parts) == 2:
            return parts[0], parts[1]
    try:
        p = urlparse(url_or_nwo)
        if 'github.com' not in p.netloc:
            return None, None
        parts = p.path.strip('/').split('/')
        if len(parts) >= 2:
            return parts[0], parts[1]
    except Exception:
        return None, None
    return None, None


def fetch_movies_from_raw(raw_url):
    try:
        r = requests.get(raw_url, timeout=6)
        r.raise_for_status()
        data = r.json()
        if isinstance(data, list):
            return data
    except Exception:
        return None


def fetch_movies_from_repo(owner, repo):
    # Try main branch first, then master
    branches = ['main', 'master']
    for b in branches:
        raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{b}/movies.json"
        data = fetch_movies_from_raw(raw)
        if data:
            return data
    return None


@app.route('/')
def index():
    # Two ways to specify a GitHub data source:
    # 1) repo param: full GitHub URL or owner/repo -> looks for movies.json in repo
    # 2) raw param: direct raw.githubusercontent.com URL to a JSON file
    repo_param = request.args.get('repo')
    raw_param = request.args.get('raw')

    movies = None
    source = None

    if raw_param:
        movies = fetch_movies_from_raw(raw_param)
        source = raw_param

    if not movies and repo_param:
        owner, repo = parse_owner_repo(repo_param)
        if owner and repo:
            movies = fetch_movies_from_repo(owner, repo)
            source = f"https://github.com/{owner}/{repo} (movies.json)"

    if not movies:
        movies = DEFAULT_MOVIES
        source = 'built-in sample'

    return render_template('index.html', movies=movies, source=source)


if __name__ == '__main__':
    app.run(debug=True)
