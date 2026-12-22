import os
import requests
API_KEY = os.environ.get("EXCHANGE_RATE_API_KEY")
if not API_KEY:
    raise SystemExit("Set the EXCHANGE_RATE_API_KEY environment variable first.")
API_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
rates_cache = {}
def load_rates():
    if rates_cache:
        return rates_cache
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    if data.get("result") != "success":
        raise ValueError(f"API error: {data.get('error-type', 'unknown error')}")
    rates_cache.update(data["conversion_rates"])
    return rates_cache
def get_rate(currency):
    rate = load_rates().get(currency)
    if rate is None:
        raise ValueError(f"Unknown currency '{currency}'")
    return rate
def convert(amount, from_cur, to_cur):
    """Convert via USD: from_cur -> USD -> to_cur."""
    return amount / get_rate(from_cur) * get_rate(to_cur)
def main():
    print("Currency Converter (type 'q' to quit)")
    while True:
        text = input("\nAmount: ")
        if text.lower() == "q":
            break
        try:
            amount = float(text)
            from_cur = input("From (e.g. USD): ").upper()
            to_cur = input("To (e.g. INR): ").upper()
            result = convert(amount, from_cur, to_cur)
            print(f"{amount} {from_cur} = {result:.2f} {to_cur}")
        except ValueError as e:
            print("Error:", e)
        except requests.RequestException as e:
            print("Network/API problem:", e)
if __name__ == "__main__":
    main()