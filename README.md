# F1 Stats API

A REST API written in Python that serves Formula 1 statistics from a SQLite database. The data comes from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1), the open-source successor to the Ergast F1 API.

> Unofficial project. Not affiliated with Formula 1, the FIA or any team.

**Live demo:** https://f1-stats-api.vercel.app/docs

**Kurzbeschreibung (Deutsch):** Eine REST-API in Python, die Formel-1-Statistiken aus einer SQLite-Datenbank bereitstellt. Die Daten stammen von der Jolpica-F1-API. Inoffizielles Projekt, nicht mit der Formel 1 verbunden.

![API documentation page](docs/screenshot.png)

## What it does

The API answers questions about Formula 1 seasons, races, drivers and circuits. Each question is a URL. For example, `GET /seasons/2024/standings` returns the 2024 driver points, sorted from highest to lowest. Other programs, such as a website, can request these URLs and display the JSON response.

The interactive page at `/docs` lists every endpoint. You can run any request from the browser with **Try it out**.

## Features

- List the seasons in the database
- Race calendar for a season
- Driver standings for a season, with points summed in SQL using `GROUP BY`
- Driver details with a win count
- Past race winners at a circuit, using SQL `JOIN`
- Automatic documentation at `/docs`
- Input validation, with 404 and 422 errors
- Automated tests that use a separate test database

## Endpoints

| Method | Path | Question it answers |
|---|---|---|
| GET | `/seasons` | Which seasons are in the database? |
| GET | `/seasons/{year}/races` | What races were held in a season? |
| GET | `/seasons/{year}/standings` | Who scored the most points in a season? |
| GET | `/drivers/{driver_id}` | Who is this driver, and how many races did they win? |
| GET | `/circuits/{circuit_id}/winners` | Who won the races held at this circuit? |

Examples you can open in a browser:

```
https://f1-stats-api.vercel.app/seasons
https://f1-stats-api.vercel.app/seasons/2024/standings
https://f1-stats-api.vercel.app/drivers/max_verstappen
https://f1-stats-api.vercel.app/circuits/bahrain/winners
```

Errors:
- **404** when a season, driver or circuit is not in the database
- **422** when a year is outside 1950 to 2100 or has the wrong format

## Tech stack

- Python 3.11+
- FastAPI and Uvicorn
- SQLite, using Python's built-in `sqlite3` module with no ORM
- Pydantic for response models
- Requests for importing the data
- Pytest for tests
- Vercel for hosting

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
├── index.py           # entry point for Vercel
├── vercel.json        # tells Vercel to include the database file
├── ingest.py          # downloads data from Jolpica into SQLite
├── f1.db              # data snapshot for the live demo
├── pytest.ini
└── requirements.txt
```

## Run it locally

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

This creates or updates `f1.db`. The script waits between requests to be polite to the Jolpica API. Running it again adds no duplicate rows.

### 2. Start the API

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try every endpoint.

## Running the tests

```bash
pytest -v
```

The tests use a temporary database with hand-written sample data. They never call the Jolpica API.

## Notes and limitations

- Standings use race results only. Sprint points are not included, so totals can differ from the official championship table.
- Only the seasons loaded into `f1.db` are available.
- The copy of `f1.db` in this repo is a snapshot for the live demo. To refresh it, run `ingest.py` locally and commit the new file.

## Data source

Formula 1 data from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1). Please read its terms of use before reusing the data.

## Author

Yassine El Mourabit, aspiring Fachinformatiker für Anwendungsentwicklung.