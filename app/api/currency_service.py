import requests


class CurrencyService:
    """
    Responsible for fetching currency exchange rates from external API.
    """

    BASE_URL = "https://open.er-api.com/v6/latest/"

    def __init__(self, base_currency="GBP", target_currency="EUR", timeout=10):
        self.base_currency = base_currency
        self.target_currency = target_currency
        self.timeout = timeout

    def get_exchange_rate(self):
        """
        Fetch exchange rate from base_currency to target_currency.
        """
        url = f"{self.BASE_URL}{self.base_currency}"

        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()

            data = response.json()

            if data.get("result") != "success":
                print("API did not return success.")
                return None

            rate = data["rates"].get(self.target_currency)

            if rate is None:
                print("Target currency not found in API response.")
                return None

            return rate

        except requests.RequestException as e:
            print(f"API request error: {e}")
            return None
