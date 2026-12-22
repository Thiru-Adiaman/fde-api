
def main():
    print(get_value())

def get_value():
    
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
            
    value = round(value)  
    if (value>=99):
        return "F"
    elif (value<=1):
        return "E"
    else:
        return (str(value)+"%")
    
if __name__ == "__main__":
    main()