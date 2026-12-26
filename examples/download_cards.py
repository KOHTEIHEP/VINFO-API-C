"""Download animated player cards as MP4.

    python download_cards.py            first 5 cards
    python download_cards.py 10         first 10 cards
    python download_cards.py 3 Mastery  3 cards with "Mastery" in the name
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://data.vinfo-api.com"


def fetch(url):
    request = Request(url, headers={"User-Agent": "vinfo-api-example"})
    with urlopen(request, timeout=60) as response:
        return response.read()


params = {"animated": "true", "fields": "name,animation", "limit": sys.argv[1] if len(sys.argv) > 1 else "5"}
if len(sys.argv) > 2:
    params["search"] = sys.argv[2]

folder = Path("cards")
folder.mkdir(exist_ok=True)
for card in json.loads(fetch(f"{API}/playerCards?{urlencode(params)}"))["data"]:
    path = folder / (re.sub(r'[\\/:*?"<>|]', "", card["name"]) + ".mp4")
    path.write_bytes(fetch(card["animation"]["mp4"]))
    print(path)
