import sys

def main():
    print(read_lines_of_code())


def read_lines_of_code():
    no_of_lines = 0
    #first check if there are no arguments or too many arguments
    if (len (sys.argv) < 2):
        sys.exit("Too few command-line arguments")
    elif (len(sys.argv) > 2):
        sys.exit("Too many command-line arguments")
    else:
        #check if the file is a py file
        if not sys.argv[1].endswith(".py"):
            sys.exit("Not a Python file")
        else:
            #check if file exists
            try:
                file = sys.argv[1]
                with open(file, "r", encoding="utf-8") as file:
                    for line in file:
                        #if not "#" in line or  not line.strip() == "":
                        if not (line.lstrip().startswith("#") or line.strip() == ""):
                            no_of_lines += 1
                        
            except FileNotFoundError:
                sys.exit("File does not exist")
    return no_of_lines 
     
if __name__ == "__main__":
    main()