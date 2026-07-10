"""Fetch raw match data for the three 2026 WC fixtures from the ESPN Soccer API.

Re-running this refreshes data/raw/espn_<gameId>.json.
"""
import json
import os
import urllib.request

GAME_IDS = {
    760433: "Argentina 3-0 Algeria (Group J, Jun 16 2026, Kansas City)",
    760483: "Jordan 1-3 Argentina (Group J, Jun 27 2026, Dallas)",
    760509: "Argentina 3-2 Egypt (Round of 16, Jul 7 2026, Atlanta)",
}
URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/summary?event={}"
OUT_DIR = os.path.join(os.path.dirname(__file__), "raw")

if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    for game_id, label in GAME_IDS.items():
        with urllib.request.urlopen(URL.format(game_id)) as resp:
            data = json.load(resp)
        path = os.path.join(OUT_DIR, f"espn_{game_id}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        print(f"saved {path}  <- {label}")
