import pytest
from fastapi.testclient import TestClient

from app.database import get_connection, init_db
from app.main import app, get_db

FIXTURE_SQL = """
INSERT INTO seasons (year) VALUES (2024);

INSERT INTO circuits (circuit_id, name, country) VALUES
  ('bahrain', 'Bahrain International Circuit', 'Bahrain'),
  ('jeddah', 'Jeddah Corniche Circuit', 'Saudi Arabia');

INSERT INTO drivers (driver_id, given_name, family_name, nationality) VALUES
  ('max_verstappen', 'Max', 'Verstappen', 'Dutch'),
  ('hamilton', 'Lewis', 'Hamilton', 'British');

INSERT INTO constructors (constructor_id, name) VALUES
  ('red_bull', 'Red Bull'),
  ('mercedes', 'Mercedes');

INSERT INTO races (id, season_year, circuit_id, round, name, date) VALUES
  (1, 2024, 'bahrain', 1, 'Bahrain Grand Prix', '2024-03-02'),
  (2, 2024, 'jeddah', 2, 'Saudi Arabian Grand Prix', '2024-03-09');

INSERT INTO results (race_id, driver_id, constructor_id, grid, position, points) VALUES
  (1, 'max_verstappen', 'red_bull', 1, 1, 25),
  (1, 'hamilton', 'mercedes', 3, 2, 18),
  (2, 'max_verstappen', 'red_bull', 2, 1, 25),
  (2, 'hamilton', 'mercedes', 5, 3, 15);
"""


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test.db"
    init_db(db_path)
    conn = get_connection(db_path)
    conn.executescript(FIXTURE_SQL)

    def override_get_db():
        yield conn

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    conn.close()