def main():
    groceryDict = {}
    while True:
        try:
            item = input()
            if item.upper() not in groceryDict:
                groceryDict[item.upper()] = 1
            else:
                count = groceryDict[item.upper()]+1
                groceryDict[item.upper()]=count
            
        except EOFError:
            break
    
    groceryDict = dict(sorted(groceryDict.items()))
    items = list(groceryDict.keys())
    qty = list(groceryDict.values())
    for i in range(0, len(items)):
        print( str(qty[i])+" "+str(items[i]))
    
if __name__ == "__main__":    
    main()