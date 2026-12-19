def test_list_seasons(client):
    response = client.get("/seasons")
    assert response.status_code == 200
    assert response.json() == [2024]


def test_races_for_season(client):
    response = client.get("/seasons/2024/races")
    races = response.json()
    assert response.status_code == 200
    assert len(races) == 2
    assert races[0]["name"] == "Bahrain Grand Prix"


def test_unknown_season_returns_404(client):
    response = client.get("/seasons/2010/races")
    assert response.status_code == 404


def test_year_out_of_range_returns_422(client):
    response = client.get("/seasons/1800/races")
    assert response.status_code == 422


def test_standings_sum_points_per_driver(client):
    response = client.get("/seasons/2024/standings")
    standings = response.json()
    assert response.status_code == 200
    assert standings[0]["driver_id"] == "max_verstappen"
    assert standings[0]["points"] == 50
    assert standings[1]["points"] == 33


def test_driver_wins_are_counted(client):
    response = client.get("/drivers/max_verstappen")
    assert response.status_code == 200
    assert response.json()["wins"] == 2


def test_unknown_driver_returns_404(client):
    response = client.get("/drivers/nobody")
    assert response.status_code == 404


def test_circuit_winners(client):
    response = client.get("/circuits/bahrain/winners")
    winners = response.json()
    assert response.status_code == 200
    assert len(winners) == 1
    assert winners[0]["driver_id"] == "max_verstappen"