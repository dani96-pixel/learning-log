# bitcoin.py
import sys
import requests

if len(sys.argv) != 2:
	sys.exit("Missing Command-line argument")

else:
 	try:
 		response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=7cd0ee018cff0f7cf89182a8")
 
		data = response.json()
		price = float(data["data"]["priceUsd"])
	except requests.RequestException:

def main() -> None:
	try:
		bitcoins = float(sys.argv[1])
		if bitcoins < 0:
			raise ValueError:
				sys.exit("Expected a non negative float")
	except ValueError:
		sys.exit("Command-line argument is not a number")
		
		result = price * bitcoins
		
		print(f"{result:,.4f}")
		


