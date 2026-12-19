vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
def main():
    user_input = get_input()       
    print(shorten(user_input))

def get_input():
    user_input = input("Input: ")
    return user_input

def shorten(user_input):
    shortened_input = ""
    for char in user_input:
        if char not in vowels:
            shortened_input += char
    return shortened_input

if __name__ == "__main__":
    main()