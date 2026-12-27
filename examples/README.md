# Examples

Four small programs that use [data.vinfo-api.com](https://data.vinfo-api.com). They need no extra libraries: Python 3 for `.py`, Node.js 18 or newer for `.mjs`, and any browser for `.html`. The output below is real, so prices and random results may differ when you run them.

## Skin prices to CSV

[skin_prices.py](skin_prices.py) saves skins and their prices to `skin_prices.csv`, which opens in Excel or Google Sheets.

```sh
python skin_prices.py                 # all skins that have a price
python skin_prices.py Vandal          # one weapon
python skin_prices.py Vandal,Phantom  # several weapons
```

![Command output and the first rows of skin_prices.csv](../docs/examples/skin_prices.webp)

## Animated player cards

[download_cards.py](download_cards.py) downloads animated player cards as MP4 to the `cards` folder. The picture shows the downloaded videos below the output.

```sh
python download_cards.py            # first 5 cards
python download_cards.py 10         # first 10 cards
python download_cards.py 3 Mastery  # 3 cards with "Mastery" in the name
```

![Command output and four downloaded cards playing](../docs/examples/download_cards.webp)

## Random skin

[random-skin.mjs](random-skin.mjs) prints a random skin with its price, edition, bundles and an image link. The picture shows that image below the output.

```sh
node random-skin.mjs          # any weapon
node random-skin.mjs Vandal   # one weapon
```

![Three runs of the command, each with a different skin](../docs/examples/random-skin.webp)

## Skin gallery

[gallery.html](gallery.html) is a page with weapon and price filters. Download it and open it in a browser, no server is needed.

![Skin gallery with the weapon and price being changed](../docs/examples/gallery.webp)
