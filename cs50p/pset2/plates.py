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

    if len(plate) >= 2 and len(plate) < 7:
        #length is valid, continue to check other conditions
        #check for fist two characters to be letters
        if plate[0].isalpha() and plate[1].isalpha():
            #first two characters are letters, continue to check other conditions
            #check for numbers in the plate
            if any(char.isdigit() for char in plate):
                
                first_digit = True
                for i in range(2, len(plate)):
                    
                    if plate[i].isdigit() and first_digit:
                        #check if the number is 0
                        
                        if first_digit:
                            
                            if plate[i] == "0":
                                #first number is 0, return False
                                return False
                            else:
                                first_digit = False
                    elif not first_digit and plate[i].isalpha():
                        return False
                    
                if plate[len(plate)-1].isalpha():
                        return False
                else: 
                        return True    
            else:
                return True  
            
        else:
            #first two characters are not letters, return False
            return False
    else:
        return False
 
main()