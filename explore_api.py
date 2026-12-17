import requests
#import json



URL = "https://api.jolpi.ca/ergast/f1/2024/races.json"

response = requests.get(URL, timeout=10)
response.raise_for_status()

data = response.json()
races = data["MRData"]["RaceTable"]["Races"]

print(f"Number of races: {len(races)}")
for race in races[:3]:
    print(race["round"], race["raceName"], race["date"],race["Circuit"]["circuitName"], race["Circuit"]["Location"]["country"])

# Use when you need to visualise the JSON Tree :
#print(json.dumps(races[0], indent=2))