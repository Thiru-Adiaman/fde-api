import requests
import sys
import os


def main():
    try:
        API_KEY = os.environ.get("COINCAP_API_KEY")
        if not API_KEY:
            sys.exit("Missing COINCAP_API_KEY")
        URL = "https://rest.coincap.io/v3/assets/bitcoin?apiKey="
        
        no_of_bit_coins = float(sys.argv[1])
        response = requests.get(URL+API_KEY, timeout=10)
        if response.status_code == 200:
            price_usd = float(response.json().get("data").get("priceUsd"))
            total = price_usd*no_of_bit_coins
            print(f"${total:,.4f}")
        else:
            response.raise_for_status()    
        
    except IndexError:
        sys.exit("Missing command-line argument")     
    except ValueError:
        sys.exit("Command-line argument is not a number")
    except requests.RequestException:
        sys.exit("Error in request url")
       
    
if __name__ == "__main__":
    main()