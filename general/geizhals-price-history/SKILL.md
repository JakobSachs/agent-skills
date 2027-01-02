---
name: geizhals-price-history
description: "Fetch Geizhals price history for one product or a filtered product group, compute median or average price development and plot it. Includes premade market presets for 1TB/4TB M.2 SSDs, 1TB/4TB HDDs and 16GB DDR4/DDR5 RAM sticks. Use for Geizhals price charts, market trends or bulk price aggregation. Not for product recommendations, current stock checks or other retailers."
---

# Geizhals price history

Use the bundled `scripts/geizhals_prices.py` from this skill's directory. It uses only Python's standard library, reads Geizhals listing pages, discovers product ids, fetches each product's daily price history and stores it in SQLite. For charts, run `scripts/plot_chart.py`, which uses seaborn and pandas. Run it with `uv run --with seaborn python3 scripts/plot_chart.py ...` so dependencies stay outside the system Python, or use any environment where seaborn and pandas are installed. The main script's `--plot-out` SVG is a no-dependency fallback; prefer the seaborn PNG for answers.

## Premade market presets

Use `--preset <name>` for standard product groups. The definitions live in `presets.json` and `presets` lists them:

- `ssd-1tb-m2`: 1TB (960-1024GB) M.2 SSDs, PCIe and SATA
- `ssd-4tb-m2`: 4TB (3.84-4TB) M.2 SSDs, PCIe and SATA
- `hdd-1tb`: 1TB 3.5-inch SATA 6Gb/s HDDs
- `hdd-4tb`: 4TB 3.5-inch SATA 6Gb/s HDDs
- `ram-16gb-ddr4`: 16GB single-module UDIMM non-ECC DDR4 sticks
- `ram-16gb-ddr5`: 16GB single-module UDIMM non-ECC DDR5 sticks

For a broad market question such as "plot the last year of 4TB M.2 SSD prices":

```sh
python3 scripts/geizhals_prices.py query \
  --preset ssd-4tb-m2 --days 365 --bucket week --metric median \
  --db "$HOME/.local/share/geizhals-prices/geizhals.sqlite" \
  --out artifacts/geizhals-price-history/ssd-4tb-m2-365d-median.csv
uv run --with seaborn python3 scripts/plot_chart.py \
  artifacts/geizhals-price-history/ssd-4tb-m2-365d-median.csv \
  --metric median --bucket week --out artifacts/geizhals-price-history/ssd-4tb-m2-365d-median.png \
  --title 'Geizhals median price: 4TB M.2 SSDs'
```

Keep one SQLite database at `~/.local/share/geizhals-prices/geizhals.sqlite`. Write the CSV and SVG plot into the workspace under `artifacts/geizhals-price-history/`.

## Answer a price-development request

For a filtered product group without a preset, use `--category` and `--text`, or `--url` for a supplied Geizhals filter URL. For a question such as "plot the last 3 months of 1TB M.2 SSD average prices":

```sh
python3 scripts/geizhals_prices.py query \
  --category hdssd --text '1TB M.2 SSDs' \
  --days 91 --loc de --metric median \
  --db "$HOME/.local/share/geizhals-prices/geizhals.sqlite" \
  --out artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.csv
uv run --with seaborn python3 scripts/plot_chart.py \
  artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.csv \
  --metric median --bucket day --out artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.png \
  --title 'Geizhals median price: 1TB M.2 SSDs'
```

To compare several saved CSVs, pass them together with `--grid` and repeat `--title` for each file. The plotter uses seaborn's whitegrid style, a shared colour, filled area, a highlighted latest point and compact date ticks.

For a filtered product group, use `--metric median` by default because a few high-priced outliers can distort the arithmetic mean. Use `--metric average` when the user explicitly asks for the mean, or `min`/`max` when requested. The CSV always includes all statistics; `--metric` chooses which one is plotted. Match the plot title and subtitle to the selected metric.

Map the requested period to the API window: `7`, `31`, `91`, `183`, `365` or `9999`. Use `91` for three months, `365` for a year and `all` or `9999` for all retained history. For a long period, reduce plot clutter with `--bucket week` or `--bucket month`. The CSV then has one row per bucket, using the bucket end date. The locale is `de` by default; use `at`, `eu`, `pl` or `uk` for another Geizhals market.

If the user supplies a category or filter URL, pass it with `--url` instead of `--category` and `--text`. Use `--url` when simple filter words do not resolve or the request needs filters that do not match Geizhals labels. The script prints the resolved filter tokens before fetching. For `1TB M.2 SSDs` it resolves `1TB` to `8250_1TB (960-1024GB)` and `M.2` to `7176_M.2`.

## Present the result

The plot shows the selected daily statistic of available positive prices, with the latest value labelled. The CSV has these columns:

```
date,average_price,median_price,min_price,max_price,product_count
```

`product_count` is the number of matched products with a positive price on that day. Products without an offer are excluded from that day's average. Report the date range, the latest value, the change across the range and any substantial change in sample size. For all-history plots, mention that early periods are based on today's surviving product set and can have very few products. Link or embed the PNG plot and mention the CSV. Keep the answer short.

## Reuse stored data

Each query records a collection id and prints it. Recompute or replot without fetching again:

```sh
python3 scripts/geizhals_prices.py aggregate \
  --db "$HOME/.local/share/geizhals-prices/geizhals.sqlite" \
  --collection-id 1 --days 91 --metric median \
  --out artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.csv
uv run --with seaborn python3 scripts/plot_chart.py \
  artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.csv \
  --metric median --bucket day --out artifacts/geizhals-price-history/ssd-1tb-m2-91d-median.png
```

List stored collections with `collections --db ...` and individual products with `list --db ...`. Use `fetch` for one product URL or id when the user asks about a single product rather than a group.

## Limits and timing

History requests run in parallel with 8 workers by default, and each worker waits 1.5 seconds between its own requests. Preset definitions are in `presets.json`; add new product groups there with their Geizhals category and filter tokens. Each request returns the full selected days window for one product; the Geizhals endpoint does not accept several products in one history request. A filter matching hundreds of products takes a couple of minutes; read the progress on stderr and allow enough time. Use `--workers` or `--delay` to adjust concurrency and spacing. Use `--max-products` or `--max-pages` only for a quick trial, not for the final answer. If Geizhals returns a Cloudflare challenge, reduce `--workers` or raise `--delay` rather than retrying aggressively. The price-history endpoint is public but undocumented, so its response shape may change.
