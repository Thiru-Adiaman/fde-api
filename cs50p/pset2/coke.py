accepted_denominations = [25, 10, 5]
def main():
    total = 0
    while total < 50:   
        inserted_coin = get_input()
        if check_coin(inserted_coin): 
            total +=int(inserted_coin) 
            if total >= 50:
                print("Change Owed:", total - 50)
            elif total < 50:
                print("Amount Due: ", 50 - total)

        

def get_input():
    coin= input("insert coin: ")
    return coin

def check_coin(inserted_coin):
    if inserted_coin is None or inserted_coin == "":
        print("no coin inserted")
        return False
    else:
        if int(inserted_coin) in accepted_denominations:
            return True
        else:
            print("Not an accepted denomination, accepted denominations are 25, 10, and 5 cents.")
            return False
            
main()
