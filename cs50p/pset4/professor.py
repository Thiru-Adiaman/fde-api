import random

def main():
    level = get_level()
    generate_integer(level, 10)
   
def get_level():
    while True:
        level = input("Level: ")
        try:
            if int(level) in [1,2,3]:
                return int(level)
        except ValueError:
            pass
               
def generate_integer(level, no_of_problems):
    up_dig_dict = {1: 9, 2: 99, 3: 999}
    down_dig_dict = {1: 0, 2: 10, 3: 100}
    displayed_problems = 0
    wrong_answer = 0
    while displayed_problems < no_of_problems:
        displayed_problems = displayed_problems+1
        x = random.randint(down_dig_dict[level], up_dig_dict[level])
        y = random.randint(down_dig_dict[level], up_dig_dict[level])
        user_try = 0
        user_error = False
        while True:
            user_ans = (input(str(x)+" + "+str(y)+" = "))            
            try:
                if int(user_ans) != x+y:
                    user_try = user_try+1
                    print("EEE")
                    if not user_error:
                        wrong_answer = wrong_answer+1
                        user_error = True
                    if user_try == 3:
                        print("Correct Answer: "+str(x+y))
                        break
                        
                else:
                    break
            except ValueError:
                user_try = user_try+1
                print("EEE")
                if not user_error:
                    wrong_answer = wrong_answer+1
                    user_error = True
                if user_try == 3:
                    print("Correct Answer: "+str(x+y))
                    break
                pass     
    print ("Score: "+str(10-wrong_answer))
   
     
if __name__ == "__main__":
    main()