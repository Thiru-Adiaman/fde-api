import requests
import sys
import os
import json

def main():
    try:
        API_KEY = os.environ.get("COINCAP_API_KEY")
        URL = "https://rest.coincap.io/v3/assets/bitcoin?apiKey="
        
        no_of_bit_coins = float(sys.argv[1])
        response = requests.get(URL+API_KEY)
        if response.status_code == 200:
            price_usd = float(response.json().get("data").get("priceUsd"))
            total = price_usd*float(sys.argv[1])
            print(f"{total:.4f}")
            
        
    except IndexError:
            sys.exit("Missing command-line argument")     
    except ValueError:
        sys.exit("Comman-line argument is not a number")
    except requests.exceptions:
        sys.exit("Error in request url")
       
    
if __name__ == "__main__":
    main()