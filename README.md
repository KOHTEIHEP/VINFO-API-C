# VINFO-API C

<img width="2131" height="1308" alt="image" src="https://github.com/user-attachments/assets/72a87118-7399-4605-aec2-66b7fd1017dd" />

All of VALORANT in one API: skins, bundles, prices, agent mastery, and animated player cards. The data, images, and animations are taken directly from the game files. Responses are JSON, in English or Russian.

| Address | What is there |
|---|---|
| [data.vinfo-api.com](https://data.vinfo-api.com) | JSON data |
| media.vinfo-api.com | Images, animations and sounds, linked from the JSON |
| [dashboard.vinfo-api.com](https://dashboard.vinfo-api.com) | Query builder with examples, field reference and ready-made code |

## Dashboard

Pick a section, set the conditions, and copy the finished query or code.

[![Query builder with Vandal skins above 2,000 VP](docs/dashboard.webp)](https://dashboard.vinfo-api.com/weaponSkins?weapon=Vandal&priceFrom=2000&sort=-price)

[![All sections of the API](docs/sections.webp)](https://dashboard.vinfo-api.com)

## Quick start

Vandal skins that cost 2,000 VP or more, most expensive first:

```http
GET https://data.vinfo-api.com/weaponSkins?weapon=Vandal&priceFrom=2000&sort=-price
```

The same query cut down to two items and the fields you need, with `&limit=2&fields=name,price`:

```json
{
  "data": [
    {
      "id": "2EF9EE97-4735-E7D9-069F-FB80541468B5",
      "name": "ORA by OneTap Vandal",
      "price": { "85ad13f7-3d1b-5128-9eb2-7cd8ee0b5741": 2475 }
    },
    {
      "id": "18609205-4EDB-5966-CFF8-0FBA0230BA1E",
      "name": "Elderflame Vandal",
      "price": { "85ad13f7-3d1b-5128-9eb2-7cd8ee0b5741": 2475 }
    }
  ]
}
```

The price key is the currency ID: `85ad13f7-3d1b-5128-9eb2-7cd8ee0b5741` is VALORANT Points, `e59aa87c-4cbf-517a-5983-6e81511be9b7` is Radianite. In a query, just write `price`.

```js
const res = await fetch('https://data.vinfo-api.com/weaponSkins?weapon=Vandal&priceFrom=2000&sort=-price');
const { data } = await res.json();
```

```python
import requests

data = requests.get("https://data.vinfo-api.com/weaponSkins?weapon=Vandal&priceFrom=2000&sort=-price").json()["data"]
```

## Sections

Each section is an address: `data.vinfo-api.com/<section>`. Counts are for patch 13.11.

**Items**

| Section | Items | Contents |
|---|---:|---|
| [`weaponSkins`](https://data.vinfo-api.com/weaponSkins) | 1443 | Weapon skins with levels, chromas and prices |
| [`weaponSkins2`](https://data.vinfo-api.com/weaponSkins2) | 21 | The same skins grouped by weapon |
| [`bundles`](https://data.vinfo-api.com/bundles) | 332 | Bundles and their contents |
| [`playerCards`](https://data.vinfo-api.com/playerCards) | 1040 | Player cards, including 162 animated ones |
| [`sprays`](https://data.vinfo-api.com/sprays) | 943 | Sprays with animations and sounds |
| [`charms`](https://data.vinfo-api.com/charms) | 929 | Gun buddies |
| [`flexes`](https://data.vinfo-api.com/flexes) | 24 | Flexes |
| [`playerTitles`](https://data.vinfo-api.com/playerTitles) | 460 | Player titles |
| [`levelBorders`](https://data.vinfo-api.com/levelBorders) | 25 | Level borders |

**Agents**

| Section | Items | Contents |
|---|---:|---|
| [`characters`](https://data.vinfo-api.com/characters) | 30 | Agents, roles and abilities |
| [`agentMastery`](https://data.vinfo-api.com/agentMastery) | 30 | Agent mastery: poses, backgrounds, borders, voice lines |
| [`characterRoles`](https://data.vinfo-api.com/characterRoles) | 4 | Agent roles |

**Match**

| Section | Items | Contents |
|---|---:|---|
| [`weapons`](https://data.vinfo-api.com/weapons) | 34 | Weapons with cost, stats and damage |
| [`armors`](https://data.vinfo-api.com/armors) | 3 | Armor |
| [`maps`](https://data.vinfo-api.com/maps) | 27 | Maps |
| [`gameModes`](https://data.vinfo-api.com/gameModes) | 19 | Game modes |
| [`matchmakingQueues`](https://data.vinfo-api.com/matchmakingQueues) | 33 | Matchmaking queues and their maps |
| [`draftAbilities`](https://data.vinfo-api.com/draftAbilities) | 99 | Gauntlet: Glitched abilities and upgrades |
| [`draftFactions`](https://data.vinfo-api.com/draftFactions) | 8 | Gauntlet: Glitched teams |

**Progress and store**

| Section | Items | Contents |
|---|---:|---|
| [`contracts`](https://data.vinfo-api.com/contracts) | 88 | Battle passes and contracts |
| [`seasons`](https://data.vinfo-api.com/seasons) | 62 | Episodes and acts |
| [`competitiveTierTables`](https://data.vinfo-api.com/competitiveTierTables) | 5 | Competitive ranks |
| [`currencies`](https://data.vinfo-api.com/currencies) | 4 | Currencies |
| [`contentTiers`](https://data.vinfo-api.com/contentTiers) | 5 | Skin editions |
| [`themes`](https://data.vinfo-api.com/themes) | 465 | Skin collections |

In `weaponSkins2` the count is the number of weapons, and `data` is an object keyed by weapon ID instead of a list.

## Filters

| Parameter | Meaning |
|---|---|
| `weapon=Vandal` | Equals, case does not matter |
| `weapon=Vandal,Phantom` | Any of these values |
| `typeNot=act` | Not equal |
| `priceFrom=2000` | From, inclusive |
| `priceTo=900` | Up to, inclusive |
| `startTimeFrom=2026-01-01` | Not before this date |
| `contentTier=Ultra` | Edition by name or ID |
| `with=animation` | The field is filled in; `without=animation` is the opposite |
| `search=elderflame` | Part of the name, in English or Russian |

## Response options

| Parameter | Meaning |
|---|---|
| `fields=name,price` | Only these fields and `id` |
| `include=bundles` | Attach related items |
| `sort=-price` | Descending; without the minus, ascending |
| `sort=random` | Random order |
| `limit=50&page=2` | Second page of 50; without `limit` you get everything |
| `lang=ru` | Russian; English by default |

Results are in `data`. The `X-Total-Count` header holds the total number of matches. Empty fields are left out, so an item without a price has no `price` field.

## Examples

**One item by name or ID**

```http
GET https://data.vinfo-api.com/characters/Jett?fields=name,role
```

```json
{
  "data": {
    "id": "ADD6443A-41BD-E414-F6AD-E58D267F4E95",
    "name": "Jett",
    "role": "Duelist"
  }
}
```

**Weapons by cost, short**

```http
GET https://data.vinfo-api.com/weapons?costFrom=1&fields=name,cost,stats.magazineSize,stats.fireRate&sort=-cost&limit=2
```

```json
{
  "data": [
    {
      "id": "A03B24D3-4319-996D-0F8C-94BBFBA1DFC7",
      "name": "Operator",
      "cost": 4700,
      "stats": { "magazineSize": 5, "fireRate": 0.6 }
    },
    {
      "id": "63E6C2B6-4A8E-869C-3D4C-E38355226584",
      "name": "Odin",
      "cost": 3200,
      "stats": { "magazineSize": 100, "fireRate": 12 }
    }
  ]
}
```

**More queries**

| Query | Result |
|---|---|
| [`playerCards?animated=true`](https://data.vinfo-api.com/playerCards?animated=true) | Animated player cards |
| [`sprays?ownSound=true`](https://data.vinfo-api.com/sprays?ownSound=true) | Sprays with their own sound |
| [`bundles?search=Prime&include=items`](https://data.vinfo-api.com/bundles?search=Prime&include=items) | Prime bundles with their items |
| [`matchmakingQueues?enabled=true&include=maps`](https://data.vinfo-api.com/matchmakingQueues?enabled=true&include=maps) | Queues enabled right now and their maps |
| [`contracts?type=battlepass&sort=-startTime&limit=1`](https://data.vinfo-api.com/contracts?type=battlepass&sort=-startTime&limit=1) | Latest battle pass |
| [`weaponSkins?with=price&sort=random&limit=1`](https://data.vinfo-api.com/weaponSkins?with=price&sort=random&limit=1) | A random skin that has a price |

## Ready-made scripts

They are in the [examples](examples) folder and need no extra libraries.

| File | What it does | Run |
|---|---|---|
| [skin_prices.py](examples/skin_prices.py) | Saves skins and prices to a CSV file | `python skin_prices.py Vandal` |
| [download_cards.py](examples/download_cards.py) | Downloads animated player cards as MP4 | `python download_cards.py 5` |
| [random-skin.mjs](examples/random-skin.mjs) | Prints a random skin with its price, edition and bundles | `node random-skin.mjs Vandal` |
| [gallery.html](examples/gallery.html) | Skin gallery with weapon and price filters | Open in a browser |

![Skin gallery from examples/gallery.html](docs/gallery.webp)

## Errors

A mistake in a query returns status 400 with a hint, and an unknown item returns 404. For example, `weaponSkins?wepon=Vandal`:

```json
{ "error": "\"weaponSkins\" has no field \"wepon\", did you mean \"weapon\"?" }
```

---

VINFO-API C is an unofficial project and is not affiliated with Riot Games. VALORANT and its assets belong to Riot Games.
