import csv
import sys
import tabulate

def main():
    print(convert_to_table())


def convert_to_table():
    
    
    
    #first check if there are no arguments or too many arguments
    if (len (sys.argv) < 2):
        sys.exit("Too few command-line arguments")
    elif (len(sys.argv) > 2):
        sys.exit("Too many command-line arguments")
    else:
        #check if the file is a py file
        if not sys.argv[1].endswith(".csv"):
            sys.exit("Not a CSV file ")
        else:
            #check if file exists
            try:
                file = sys.argv[1]
                with open(sys.argv[1], newline="", encoding="utf-8") as file:
                    rows = list(csv.reader(file))
                        
                        
            except FileNotFoundError:
                sys.exit("File does not exist")
    return tabulate.tabulate(rows, headers="firstrow", tablefmt="pretty")
     
if __name__ == "__main__":
    main()