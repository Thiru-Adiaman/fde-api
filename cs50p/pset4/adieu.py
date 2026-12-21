import inflect

def main():
    lst_names = get_input()
    print(say_adieu(lst_names))
    
def say_adieu(lst_names):
    p = inflect.engine()
    return ("Adieu, adieu, to " + p.join(lst_names))
            
def get_input():
    lst_names = []
    while True:
        try:
            lst_names.append(input("Name: "))            
        except EOFError:
            break        
    return lst_names
   
if __name__ == "__main__":
    main()