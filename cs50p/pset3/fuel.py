
def main():
    
    value = 0
    #do input checks
    while True:
        try:
            fraction = input("Fraction: ")
            numerator = int(fraction.split("/")[0])
            denominator =  int(fraction.split("/")[1])            
            if numerator <= denominator:
                value = numerator/denominator*100
                break
            else:
                raise ValueError
                
        except ZeroDivisionError:
            #print("zero")
            pass 
        except IndexError:
            #print("index")
            pass
        except TypeError:
            #print("type")
            pass 
        except ValueError:
            pass
            
      
    if (int(value)>=99):
        print("F")    
    elif (int(value)<=1):
        print("E")
    else:
        print(str(round(value))+"%")
    
if __name__ == "__main__":
    main()