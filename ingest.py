import sys
import time

import requests

from app.database import get_connection, init_db

BASE_URL = "https://api.jolpi.ca/ergast/f1"
DELAY_SECONDS = 0.5
DEFAULT_SEASONS = [2023, 2024]


def fetch_json(path):
    url = f"{BASE_URL}/{path}"
    for attempt in range(1, 4):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            time.sleep(DELAY_SECONDS)
            return response.json()
        except requests.RequestException as error:
            print(f"  Request failed ({attempt}/3): {error}")
            time.sleep(2 * attempt)
    raise RuntimeError(f"Could not fetch {url}")


def save_race(conn, season, race):
    circuit = race["Circuit"]
    round_number = int(race["round"])

    conn.execute(
        "INSERT OR IGNORE INTO circuits (circuit_id, name, country) VALUES (?, ?, ?)",
        (circuit["circuitId"], circuit["circuitName"], circuit["Location"]["country"]),
    )
    conn.execute(
        "INSERT OR IGNORE INTO races (season_year, circuit_id, round, name, date) "
        "VALUES (?, ?, ?, ?, ?)",
        (season, circuit["circuitId"], round_number, race["raceName"], race["date"]),
    )
    row = conn.execute(
        "SELECT id FROM races WHERE season_year = ? AND round = ?",
        (season, round_number),
    ).fetchone()
    return row["id"]


def save_result(conn, race_id, result):
    driver = result["Driver"]
    constructor = result["Constructor"]

    conn.execute(
        "INSERT OR IGNORE INTO drivers (driver_id, given_name, family_name, nationality) "
        "VALUES (?, ?, ?, ?)",
        (driver["driverId"], driver["givenName"], driver["familyName"], driver["nationality"]),
    )
    conn.execute(
        "INSERT OR IGNORE INTO constructors (constructor_id, name) VALUES (?, ?)",
        (constructor["constructorId"], constructor["name"]),
    )
    conn.execute(
        "INSERT OR IGNORE INTO results "
        "(race_id, driver_id, constructor_id, grid, position, points) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (
            race_id,
            driver["driverId"],
            constructor["constructorId"],
            int(result["grid"]),
            int(result["position"]),
            float(result["points"]),
        ),
    )


def ingest_season(conn, season):
    print(f"Season {season}")
    conn.execute("INSERT OR IGNORE INTO seasons (year) VALUES (?)", (season,))

    data = fetch_json(f"{season}/races.json")
    races = data["MRData"]["RaceTable"]["Races"]

    for race in races:
        race_id = save_race(conn, season, race)

        data = fetch_json(f"{season}/{race['round']}/results.json")
        race_tables = data["MRData"]["RaceTable"]["Races"]
        results = race_tables[0]["Results"] if race_tables else []

        for result in results:
            save_result(conn, race_id, result)

        conn.commit()
        print(f"  Round {race['round']}: {race['raceName']} ({len(results)} results)")


def main():
    seasons = [int(arg) for arg in sys.argv[1:]] or DEFAULT_SEASONS
    init_db()
    conn = get_connection()
    for season in seasons:
        ingest_season(conn, season)
    conn.close()
    print("Done.")


if __name__ == "__main__":
    main()
