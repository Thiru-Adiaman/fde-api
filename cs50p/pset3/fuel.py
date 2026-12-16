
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
                value = numerator/0
                
        except ZeroDivisionError:
            #print("zero")
            fraction = input("Fraction: ")     
        except IndexError:
            #print("index")
            fraction = input("Fraction: ")
        except TypeError:
            #print("type")
            fraction = input("Fraction: ")    
        except ValueError:
            fraction = input("Fraction: ") 
        else:
            break       
      
    if (int(value)>=99):
        print("F")    
    elif (int(value<=1)):
        print("E")
    else:
        print(str(int(value))+"%")
    
if __name__ == "__main__":
    main()