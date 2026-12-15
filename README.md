# Currency Exchange Rate App

A small Python command-line currency converter. It uses a free exchange-rate API (no API key needed) and keeps working when the internet or the API fails.

## How it works

Rates are looked up in this order:

1. Fresh cache (saved less than 60 minutes ago)
2. Live API (`open.er-api.com`)
3. Old cache (if the API fails)
4. Built-in sample rates (if there is no cache and no internet)

The app always prints which source it used, so you know if the rates are live.

## Run it

Python 3 only. No packages to install.

```
python currency_app.py 250 USD BDT
```

Example output:

```
250.00 USD = 30,500.00 BDT   [source: SAMPLE data (offline)]
```

Currency codes are not case-sensitive (`bdt` works).

## Files

- `currency_app.py`: the app
- `currency_app_demo_cells.py`: step-by-step demos (conversion, caching, offline fallback, errors)

## Note

Sample rates are fixed numbers for offline use only, not live prices.
