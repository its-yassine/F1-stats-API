import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "f1.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS seasons (
    year INTEGER PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS circuits (
    circuit_id TEXT PRIMARY KEY,
    name       TEXT NOT NULL,
    country    TEXT
);

CREATE TABLE IF NOT EXISTS drivers (
    driver_id   TEXT PRIMARY KEY,
    given_name  TEXT NOT NULL,
    family_name TEXT NOT NULL,
    nationality TEXT
);

CREATE TABLE IF NOT EXISTS constructors (
    constructor_id TEXT PRIMARY KEY,
    name           TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS races (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    season_year INTEGER NOT NULL,
    circuit_id  TEXT NOT NULL,
    round       INTEGER NOT NULL,
    name        TEXT NOT NULL,
    date        TEXT,
    UNIQUE (season_year, round),
    FOREIGN KEY (season_year) REFERENCES seasons (year),
    FOREIGN KEY (circuit_id) REFERENCES circuits (circuit_id)
);

CREATE TABLE IF NOT EXISTS results (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    race_id        INTEGER NOT NULL,
    driver_id      TEXT NOT NULL,
    constructor_id TEXT NOT NULL,
    grid           INTEGER,
    position       INTEGER,
    points         REAL NOT NULL DEFAULT 0,
    UNIQUE (race_id, driver_id),
    FOREIGN KEY (race_id) REFERENCES races (id),
    FOREIGN KEY (driver_id) REFERENCES drivers (driver_id),
    FOREIGN KEY (constructor_id) REFERENCES constructors (constructor_id)
);
"""


def get_connection(db_path=DB_PATH):
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables(conn):
    conn.executescript(SCHEMA)
    conn.commit()


def init_db(db_path=DB_PATH):
    conn = get_connection(db_path)
    create_tables(conn)
    conn.close()


if __name__ == "__main__":
    init_db()
    conn = get_connection()
    rows = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
    ).fetchall()
    conn.close()
    print(f"Database ready: {DB_PATH}")
    print("Tables:", [row["name"] for row in rows])
