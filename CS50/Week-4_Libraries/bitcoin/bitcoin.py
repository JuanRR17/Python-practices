import sys
import requests

while True:
    try:
        n = float(sys.argv[1])
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=f2661d45a45c079351b383c045f43e41896b95e6d8af0cd4349a7157f8b40e4a")
        data = response.json()
        priceUsd = float(data["data"]["priceUsd"])
        amount = n * priceUsd
    except EOFError:
        sys.exit()
    except requests.RequestException:
        break
    except IndexError:
        sys.exit("Missing command-line arguments")
    except ValueError:
        sys.exit("Command-line argument is not a number")
    else:
        print(f"${amount:,.4f}")
        sys.exit()

