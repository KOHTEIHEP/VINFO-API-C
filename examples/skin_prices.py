"""Save weapon skins and their VP prices to a CSV file.

    python skin_prices.py                 all skins that have a price
    python skin_prices.py Vandal          one weapon
    python skin_prices.py Vandal,Phantom  several weapons
"""
import csv
import json
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://data.vinfo-api.com"
VP = "85ad13f7-3d1b-5128-9eb2-7cd8ee0b5741"  # VALORANT Points


def get(section, **params):
    url = f"{API}/{section}?{urlencode(params, safe=',')}"
    request = Request(url, headers={"User-Agent": "vinfo-api-example"})
    with urlopen(request, timeout=30) as response:
        return json.load(response)["data"]


params = {"with": "price", "sort": "-price", "fields": "name,weapon,price"}
if len(sys.argv) > 1:
    params["weapon"] = sys.argv[1]

skins = get("weaponSkins", **params)
with open("skin_prices.csv", "w", newline="", encoding="utf-8-sig") as file:
    table = csv.writer(file)
    table.writerow(["name", "weapon", "price_vp"])
    table.writerows([s["name"], s["weapon"], s["price"].get(VP, "")] for s in skins)

print(f"Saved {len(skins)} skins to skin_prices.csv")
