import sys
import random
from pyfiglet import Figlet as fl
figlet = fl()

def main():
    #check input
    if check_input():
        text = get_input()
        
        print(beautify(text))
    else:
        sys.exit("Invalid usage")
        
    
def beautify(text):
    if len(sys.argv) == 1:        
        figlet.setFont(font=random.choice(figlet.getFonts()))
    else:
        figlet.setFont(font=sys.argv[2])
    
    return figlet.renderText(text)
    
    
def get_input():
    return(input("Input: "))
    
def check_input():
    if len (sys.argv) == 1:
        #randomize choice
        return True
    if len (sys.argv) != 3:
        return False
    if sys.argv[1] not in ["-f", "--font"]:
        return False
    if sys.argv[2] not in figlet.getFonts():
        return False
    return True
        
        

if __name__ == "__main__":
    main()