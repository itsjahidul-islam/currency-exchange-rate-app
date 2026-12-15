"""Currency Exchange Rate App - CodeWithJahid. Main file: currency_app.py (run: python currency_app.py 250 USD BDT)"""

# ===== a1 =====
from currency_app import *
rates, source = get_rates("USD")
print("source:", source)
print("1 USD =", rates["BDT"], "BDT")

# ===== a2 =====
rates = SAMPLE
print(round(convert(100, "USD", "BDT", rates), 2))
print(round(convert(5000, "BDT", "EUR", rates), 2))
print(round(convert(100, "EUR", "GBP", rates), 2))

# ===== a3 =====
def fake_api(base):                      # pretend the API worked
    return {"USD": 1.0, "BDT": 123.4, "EUR": 0.91}
rates, source = get_rates("USD", fetch=fake_api)
print(source, rates["BDT"])
rates, source = get_rates("USD", fetch=fake_api)
print(source, rates["BDT"])

# ===== a4 =====
def broken_api(base):
    raise urllib.error.URLError("no internet")
import os; os.remove("rates_cache.json")
print(get_rates("USD", fetch=broken_api)[1])      # no cache, no internet
get_rates("USD", fetch=lambda b: {"USD": 1.0, "BDT": 123.4})   # save a cache
data = json.loads(CACHE.read_text()); data["time"] -= 7200; CACHE.write_text(json.dumps(data))  # make it 2 hours old
print(get_rates("USD", fetch=broken_api)[1])      # old cache still helps

# ===== a5 =====
try:
    convert(10, "USD", "XYZ", SAMPLE)
except KeyError as e:
    print("Caught:", e)
print(round(convert(0, "USD", "BDT", SAMPLE), 2))
print(round(convert(100, "bdt", "usd", SAMPLE), 4))

# ===== a6 =====
rates = SAMPLE
print(f"{'Currency':<9}{'Per 1 USD':>10}{'1000 BDT buys':>16}")
for c in ("EUR", "GBP", "INR", "JPY"):
    print(f"{c:<9}{rates[c]:>10}{convert(1000, 'BDT', c, rates):>16.2f}")

# ===== a7 =====
import subprocess, sys
CACHE.unlink(missing_ok=True)      # start clean, like a first run
print(subprocess.run([sys.executable, "currency_app.py", "250", "USD", "BDT"], capture_output=True, text=True).stdout.strip())

# ===== x_fee =====
# extra example: a bank takes 1.5 percent. How many taka do you really get?
rates = SAMPLE
fair = convert(200, "USD", "BDT", rates)
you_get = fair * (1 - 0.015)
print(f"fair: {fair:,.0f} BDT   after fee: {you_get:,.0f} BDT   lost: {fair-you_get:,.0f} BDT")

# ===== x_cross =====
# extra example: cross rate GBP -> JPY without a direct rate
rates = SAMPLE
print(round(convert(1, "GBP", "JPY", rates), 2), "JPY for 1 GBP")
print("check via USD:", round(1 / rates["GBP"] * rates["JPY"], 2))
