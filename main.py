import requests

def convert(amount, from_currency, to_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency.upper()}"
    r = requests.get(url).json()
    rate = r["rates"].get(to_currency.upper())
    if not rate:
        print("Currency not found.")
        return
    result = amount * rate
    print(f"{amount} {from_currency.upper()} = {result:.2f} {to_currency.upper()}")

if __name__ == "__main__":
    amount   = float(input("Amount: "))
    from_cur = input("From (e.g. USD): ")
    to_cur   = input("To   (e.g. EUR): ")
    convert(amount, from_cur, to_cur)
