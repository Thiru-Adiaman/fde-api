import string

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")    

def is_valid(plate):
    valid = True
    if len(plate) < 2:
        return False
    
    #if any special characters then plate is false
    if (" " in plate) or any(char in string.punctuation for char in plate):
        valid = False
    
    #check condition 1 which is lenght is between 2 and 6 characters
    if not (len(plate) >=2 and len(plate) <= 6):
        valid = False
    #check if plate's first two characters are letters
    if not(plate[0].isalpha() and plate[1].isalpha()):
        valid = False
    #check where does the first digit appear in the plate
    first_digit_index = -1
    for i in range(len(plate)):
        if plate[i].isdigit():
            first_digit_index = i
            break
    #if the first number is 0 then fail
    if first_digit_index != -1 and plate[first_digit_index] == "0":
        valid = False    
    #from that index, if any other character is a letter then false
    if first_digit_index != -1 :
        for i in range(first_digit_index, len(plate)):
            if plate[i].isalpha():
                valid = False
        
    return valid        

if __name__ == "__main__":
    main()