# bitcoin.py

import sys
import requests


def main() -> None:
    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    # Check if argument is a number
    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    # Check if argument is non-negative
    if bitcoins < 0:
        sys.exit("Expected a non-negative float")

    # Get Bitcoin price from API
    try:
        response = requests.get(
            "https://rest.coincap.io/v3/assets/bitcoin",
            params={"apiKey": "76aa02cb2c8db416275714af5069ea81a347e35069df9e603a8ec19485568e88"},
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        price = float(data["data"]["priceUsd"])

    except requests.RequestException:
        sys.exit("API request failed")
    except (KeyError, TypeError, ValueError):
        sys.exit("Invalid API response")

    # Calculate and display result
    result = price * bitcoins
    print(f"{result:,.4f}")


if __name__ == "__main__":
    main()

