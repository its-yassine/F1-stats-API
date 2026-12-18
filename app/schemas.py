from pydantic import BaseModel


class RaceOut(BaseModel):
    id: int
    round: int
    name: str
    date: str | None
    circuit_id: str


class StandingOut(BaseModel):
    driver_id: str
    given_name: str
    family_name: str
    points: float


class DriverOut(BaseModel):
    driver_id: str
    given_name: str
    family_name: str
    nationality: str | None
    wins: int


class CircuitWinnerOut(BaseModel):
    season_year: int
    race_name: str
    driver_id: str
    given_name: str
    family_name: str
    constructor_name: str