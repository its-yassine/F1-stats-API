---
title: F1 Stats API
emoji: 🏎️
colorFrom: red
colorTo: gray
sdk: docker
app_port: 7860
pinned: false
---

# F1 Stats API


A REST API written in Python that serves Formula 1 statistics from a local SQLite database. The data comes from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1), the open-source successor to the Ergast F1 API.

> Unofficial project. Not affiliated with Formula 1, the FIA or any team.

**Kurzbeschreibung (Deutsch):** Eine kleine REST-API in Python, die Formel-1-Statistiken aus einer lokalen SQLite-Datenbank bereitstellt. Die Daten stammen von der Jolpica-F1-API. Inoffizielles Projekt, nicht mit der Formel 1 verbunden.

![API documentation page](docs/screenshot.png)

## Features

- List the seasons in the database
- Race calendar for a season
- Driver standings for a season (points summed with SQL `GROUP BY`)
- Driver details with a win count
- Past winners at a circuit (SQL `JOIN`)
- Automatic interactive documentation at `/docs`
- Input validation and proper 404 / 422 errors
- Automated tests with a separate test database

## Tech stack

- Python 3.11+
- FastAPI and Uvicorn
- SQLite (standard library `sqlite3`, no ORM)
- Pydantic for response models
- Requests for the data import
- Pytest for tests

## Project structure

```
f1-stats-api/
├── app/
│   ├── database.py    # table definitions and connection helper
│   ├── schemas.py     # Pydantic response models
│   ├── queries.py     # all SQL queries
│   └── main.py        # FastAPI routes
├── tests/
│   ├── conftest.py    # test database and fixtures
│   └── test_api.py    # endpoint tests
├── ingest.py          # downloads data from Jolpica into SQLite
├── pytest.ini
└── requirements.txt
```

## Setup

Requires Python 3.11 or newer.

```bash
git clone https://github.com/its-yassine/f1-stats-api.git
cd f1-stats-api

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 1. Load the data

```bash
python ingest.py                # loads the default seasons (2023, 2024)
python ingest.py 2022 2023      # or choose your own seasons
```

This creates `f1.db` in the project folder. The script waits between requests to be polite to the Jolpica API. Running it again adds no duplicate rows.

### 2. Start the API

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try every endpoint in the browser.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/seasons` | Seasons in the database |
| GET | `/seasons/{year}/races` | Races of a season |
| GET | `/seasons/{year}/standings` | Driver points for a season |
| GET | `/drivers/{driver_id}` | Driver details and win count |
| GET | `/circuits/{circuit_id}/winners` | Race winners at a circuit |

Examples:

```bash
curl http://127.0.0.1:8000/seasons
curl http://127.0.0.1:8000/seasons/2024/standings
curl http://127.0.0.1:8000/drivers/max_verstappen
curl http://127.0.0.1:8000/circuits/bahrain/winners
```

Errors:
- **404** when a season, driver or circuit is not in the database
- **422** when a year is outside 1950 to 2100 or has the wrong format

## Running the tests

```bash
pytest -v
```

The tests use a temporary database with hand-written sample data. They never call the Jolpica API.

## Notes and limitations

- Standings are calculated from race results only. Sprint points are not included, so totals can differ from the official championship table.
- Only the seasons you load with `ingest.py` are available.
- The database file `f1.db` is not stored in Git. Run `ingest.py` to create it.

## Data source

Formula 1 data from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1). Please read its terms of use before reusing the data.

## Author

Yassine El Mourabit, aspiring Fachinformatiker für Anwendungsentwicklung.