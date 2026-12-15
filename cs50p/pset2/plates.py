import string


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if (" " in plate) or any(char in string.punctuation for char in plate):
        #plate contains spaces or punctuation, return False
        return False

    if len(plate) > 2 and len(plate) < 7:
        #length is valid, continue to check other conditions
        #check for fist two characters to be letters
        if plate[0].isalpha() and plate[1].isalpha():
            #first two characters are letters, continue to check other conditions
            #check for numbers in the plate
            for i in range(2, len(plate)):
                if plate[i].isdigit():
                    #check if the number is 0
                    if plate[i] == "0":
                        #number cannot start with 0, return False
                        return False
                    else:
                        #first number is not 0, continue to check other conditions
                        break
            #if all conditions are met, check if last character is a letter or number
            if plate[-1].isalpha():
                #last character is a letter, return True
                return False
            else:
                #all conditions are met, 
                return True       

        else:
            #first two characters are not letters, return False
            return False
    else:
        return False
 
main()