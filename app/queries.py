def season_exists(conn, year):
    row = conn.execute(
        "SELECT 1 FROM seasons WHERE year = ?", (year,)
    ).fetchone()
    return row is not None


def circuit_exists(conn, circuit_id):
    row = conn.execute(
        "SELECT 1 FROM circuits WHERE circuit_id = ?", (circuit_id,)
    ).fetchone()
    return row is not None


def list_seasons(conn):
    rows = conn.execute(
        "SELECT year FROM seasons ORDER BY year DESC"
    ).fetchall()
    return [row["year"] for row in rows]


def list_races(conn, year):
    rows = conn.execute(
        """
        SELECT id, round, name, date, circuit_id
        FROM races
        WHERE season_year = ?
        ORDER BY round
        """,
        (year,),
    ).fetchall()
    return [dict(row) for row in rows]


def get_standings(conn, year):
    rows = conn.execute(
        """
        SELECT d.driver_id, d.given_name, d.family_name,
               SUM(r.points) AS points
        FROM results r
        JOIN races ra ON ra.id = r.race_id
        JOIN drivers d ON d.driver_id = r.driver_id
        WHERE ra.season_year = ?
        GROUP BY d.driver_id
        ORDER BY points DESC
        """,
        (year,),
    ).fetchall()
    return [dict(row) for row in rows]


def get_driver(conn, driver_id):
    row = conn.execute(
        """
        SELECT d.driver_id, d.given_name, d.family_name, d.nationality,
               (SELECT COUNT(*)
                FROM results r
                WHERE r.driver_id = d.driver_id AND r.position = 1) AS wins
        FROM drivers d
        WHERE d.driver_id = ?
        """,
        (driver_id,),
    ).fetchone()
    return dict(row) if row else None


def get_circuit_winners(conn, circuit_id):
    rows = conn.execute(
        """
        SELECT ra.season_year, ra.name AS race_name,
               d.driver_id, d.given_name, d.family_name,
               c.name AS constructor_name
        FROM results r
        JOIN races ra ON ra.id = r.race_id
        JOIN drivers d ON d.driver_id = r.driver_id
        JOIN constructors c ON c.constructor_id = r.constructor_id
        WHERE ra.circuit_id = ? AND r.position = 1
        ORDER BY ra.season_year DESC
        """,
        (circuit_id,),
    ).fetchall()
    return [dict(row) for row in rows]