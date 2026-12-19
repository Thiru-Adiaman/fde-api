accepted_denominations = [25, 10, 5]
def main():
    total = 0
    print("Amount Due: 50")
    while total < 50:   
        inserted_coin = get_input()
        if inserted_coin.isdigit():
            if check_coin(inserted_coin, total): 
                total +=int(inserted_coin) 
                if total >= 50:
                    print(f"Change Owed: {total - 50}")
                elif total < 50:
                    print(f"Amount Due: {50 - total}")  
        else:      
            print(f"Amount Due: {50 - total}") 
            
def get_input():
    coin= input("Insert Coin: ")
    return coin

def check_coin(inserted_coin, total):
    if inserted_coin is None or inserted_coin == "":
        print(f"Amount Due: {50 - total}") 
        return False
    
        
    else:
        if int(inserted_coin) in accepted_denominations:
            return True
        else:
            print(f"Amount Due: {50 - total}") 
            return False
            
if __name__ == "__main__":
    main()