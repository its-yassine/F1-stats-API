from fastapi import Depends, FastAPI, HTTPException, Path
from fastapi.responses import RedirectResponse
from app import queries
from app.database import get_connection
from app.schemas import CircuitWinnerOut, DriverOut, RaceOut, StandingOut

app = FastAPI(
    title="F1 Stats API",
    description=(
        "Formula 1 statistics from a local SQLite database. "
        "Data from the Jolpica F1 API. Unofficial project, "
        "not affiliated with Formula 1."
    ),
)

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()


@app.get("/seasons", response_model=list[int])
def list_seasons(conn=Depends(get_db)):
    return queries.list_seasons(conn)


@app.get("/seasons/{year}/races", response_model=list[RaceOut])
def list_races(year: int = Path(ge=1950, le=2100), conn=Depends(get_db)):
    if not queries.season_exists(conn, year):
        raise HTTPException(status_code=404, detail=f"Season {year} not found")
    return queries.list_races(conn, year)


@app.get("/seasons/{year}/standings", response_model=list[StandingOut])
def get_standings(year: int = Path(ge=1950, le=2100), conn=Depends(get_db)):
    if not queries.season_exists(conn, year):
        raise HTTPException(status_code=404, detail=f"Season {year} not found")
    return queries.get_standings(conn, year)


@app.get("/drivers/{driver_id}", response_model=DriverOut)
def get_driver(driver_id: str, conn=Depends(get_db)):
    driver = queries.get_driver(conn, driver_id)
    if driver is None:
        raise HTTPException(status_code=404, detail=f"Driver {driver_id} not found")
    return driver


@app.get("/circuits/{circuit_id}/winners", response_model=list[CircuitWinnerOut])
def get_circuit_winners(circuit_id: str, conn=Depends(get_db)):
    if not queries.circuit_exists(conn, circuit_id):
        raise HTTPException(status_code=404, detail=f"Circuit {circuit_id} not found")
    return queries.get_circuit_winners(conn, circuit_id)