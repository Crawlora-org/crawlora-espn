import os

from crawlora_espn import ESPNClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ESPNClient(api_key=api_key) as client:
    scoreboard = client.scoreboard(sport='basketball', league='nba')
    print('scoreboard', scoreboard)
    standings = client.standings(sport='basketball', league='nba')
    print('standings', standings)
