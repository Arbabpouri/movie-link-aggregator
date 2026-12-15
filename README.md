🌐 **English** · [فارسی](README.fa.md)

# movie-link-aggregator

[![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.141%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9?logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)](Dockerfile)

A FastAPI web application (`WhatsMyMovie`) that searches for series/movies and aggregates direct download links grouped by season, episode, and video quality into a Persian RTL web interface.

## Features

- **Asynchronous Scraping**: Queries `upko.ir` asynchronously with `httpx.AsyncClient` (15s timeout) and parses HTML results using `BeautifulSoup`.
- **Fuzzy Title Matching**: Uses `rapidfuzz` (`token_sort_ratio` with a `>= 50` score threshold) to pick the closest matching title from search results.
- **Season, Episode & Quality Grouping**: Extracts download links organized by season and episode across supported qualities (`480p`, `720p`, `1080p`, `1440p`, `2160p`, `4320p`), while filtering out online streaming (`پخش آنلاین`) links.
- **Persian RTL Web UI**: Renders a dark-themed responsive Jinja2 interface (`dir="rtl"`, `lang="fa"`, `Vazirmatn` font) for browsing download links (`movie_finded.html`) and a custom `404` page (`404.html`).
- **Docker & Deployment Support**: Multi-stage `Dockerfile` powered by `uv` and a GitHub Actions SSH deployment workflow (`.github/workflows/main.yml`).

## Tech Stack

- **Backend**: Python 3.13+, FastAPI, Uvicorn
- **Templates**: Jinja2
- **Scraping & Parsing**: `httpx`, `beautifulsoup4` (`bs4`)
- **Fuzzy Matching**: `rapidfuzz`
- **Tooling & Deployment**: `uv`, Docker, GitHub Actions

## Project Structure

```text
movie-link-aggregator/
├── .github/
│   └── workflows/
│       └── main.yml               # GitHub Actions SSH deploy workflow
├── app/
│   ├── main.py                    # Application entrypoint (Uvicorn)
│   ├── routers/
│   │   └── movie.py               # GET /movie/{name} route handler
│   ├── scrapers/
│   │   └── upko.py                # UpkoScraper for upko.ir
│   ├── settings/
│   │   └── configs.py             # FastAPI app instance & router registration
│   ├── templates/
│   │   ├── 404.html               # Custom Persian 404 page
│   │   └── movie_finded.html      # Season/episode/quality download page
│   └── utils/
│       ├── dependencies.py        # Jinja2Templates configuration
│       └── functions.py           # best_fuzzy_match() helper
├── .python-version
├── Dockerfile
├── pyproject.toml
├── uv.lock
├── README.md
└── README.fa.md
```

## Getting Started

### Prerequisites

- Python `3.13+`
- [uv](https://docs.astral.sh/uv/) (or Docker)

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Arbabpouri/movie-link-aggregator.git
cd movie-link-aggregator
```

2. Install dependencies with `uv`:

```bash
uv sync --locked
```

### Running with Docker

```bash
docker build -t movie-link-aggregator .
docker run -d --name movie-link-aggregator -p 8080:8080 movie-link-aggregator
```

> **Note:** `app/main.py` binds Uvicorn to `127.0.0.1:8080` by default.

## Configuration

No `.env` file or runtime environment variables are required. Behavior is configured in source files and CI secrets:

| Setting / Secret | Location | Default / Purpose |
| --- | --- | --- |
| `host`, `port`, `reload` | `app/main.py` | `127.0.0.1`, `8080`, `True` |
| `docs_url`, `redoc_url`, `openapi_url` | `app/settings/configs.py` | `None` (OpenAPI/Swagger UI disabled) |
| `__time_out`, `__search_url` | `app/scrapers/upko.py` | `15.0` seconds, `https://upko.ir/?s=...` |
| Match threshold | `app/utils/functions.py` | Minimum `token_sort_ratio` score of `50` |
| `HOST`, `PORT`, `USER`, `SSH_KEY` | `.github/workflows/main.yml` | GitHub Actions secrets for SSH deployment on `main` |

## Usage

Because `app/main.py` uses relative module imports and `templates/` lookup, run the server from inside the `app/` directory:

```bash
cd app
uv run main.py
```

The app will be available at `http://127.0.0.1:8080`.

### Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/movie/{name}` | Searches `upko.ir` for `{name}` using fuzzy matching and returns `movie_finded.html` (`200 OK`) with links grouped by season, episode, and quality, or `404.html` (`404 Not Found`) if no match or links are found. |

Example request in your browser:

```text
http://127.0.0.1:8080/movie/breaking%20bad
```
