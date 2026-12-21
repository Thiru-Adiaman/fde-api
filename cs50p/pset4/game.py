import random

def main():
    level = get_input_level()
    guess(random.randint(1,int(level)))
    
def guess(level):
    game_over = False    
    while not game_over:
        user_guess = input("Guess: ")
        try:
            if int(user_guess) <= 0:
                continue
            elif int(user_guess) > level:
                print("Too large!")
            elif int(user_guess) < level:
                print("Too small!")
            elif int(user_guess) == level:
                game_over = True
                print("Just right!")
        except ValueError:           
            pass     
               
def get_input_level():
    
    while True:
        level = input("Level: ")
        try:
            if int(level) > 0:
                return level                
        except TypeError:
            pass
        except ValueError:
            pass
     
if __name__ == "__main__":
    main()