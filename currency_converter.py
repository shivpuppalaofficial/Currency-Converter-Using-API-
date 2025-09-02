
import requests


def get_exchange_rate(base_currency, target_currency):
    url = f"https://api.exchangerate.host/latest?base={base_currency}&symbols={target_currency}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        rate = data["rates"].get(target_currency)
        return rate
    else:
        print("❌ Failed to fetch exchange rate")
        return None


def main():
    base = input("Enter base currency (e.g., USD): ").upper()
    target = input("Enter target currency (e.g., INR): ").upper()
    amount = float(input(f"Enter amount in {base}: "))

    rate = get_exchange_rate(base, target)
    if rate:
        converted = amount * rate
        print(f"✅ {amount} {base} = {converted:.2f} {target}")


if __name__ == "__main__":
    main()
