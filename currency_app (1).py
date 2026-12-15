"""Currency Exchange Rate App Using an API  -  CodeWithJahid
Live rates come from a free API (no key needed). If the internet or the API fails,
the app falls back to the last saved rates, then to built-in SAMPLE rates."""
import json, time, urllib.request, urllib.error
from pathlib import Path

API = "https://open.er-api.com/v6/latest/{base}"
CACHE = Path("rates_cache.json")
CACHE_MINUTES = 60
SAMPLE = {"USD": 1.0, "BDT": 122.0, "EUR": 0.92, "GBP": 0.79, "INR": 83.5, "JPY": 150.0}  # sample numbers, not live

def fetch_live(base="USD", timeout=5):
    """Ask the API for the latest rates. Returns dict of rates or raises."""
    with urllib.request.urlopen(API.format(base=base), timeout=timeout) as r:
        data = json.load(r)
    if data.get("result") != "success":
        raise ValueError("API did not return success")
    return data["rates"]

def load_cache(base):
    if not CACHE.exists():
        return None
    saved = json.loads(CACHE.read_text())
    if saved.get("base") != base:
        return None
    return saved

def get_rates(base="USD", fetch=fetch_live):
    """Return (rates, source). Order: fresh cache -> live API -> old cache -> sample."""
    saved = load_cache(base)
    if saved and (time.time() - saved["time"]) < CACHE_MINUTES * 60:
        return saved["rates"], "cache (fresh)"
    try:
        rates = fetch(base)
        CACHE.write_text(json.dumps({"base": base, "time": time.time(), "rates": rates}))
        return rates, "live API"
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        if saved:
            return saved["rates"], "cache (old)"
        return SAMPLE, "SAMPLE data (offline)"

def convert(amount, src, dst, rates):
    """rates are relative to one base currency; go src -> base -> dst."""
    src, dst = src.upper(), dst.upper()
    for c in (src, dst):
        if c not in rates:
            raise KeyError(f"Unknown currency: {c}")
    return amount / rates[src] * rates[dst]

def main(argv):
    amount, src, dst = float(argv[0]), argv[1], argv[2]
    rates, source = get_rates("USD")
    result = convert(amount, src, dst, rates)
    print(f"{amount:,.2f} {src.upper()} = {result:,.2f} {dst.upper()}   [source: {source}]")

if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
