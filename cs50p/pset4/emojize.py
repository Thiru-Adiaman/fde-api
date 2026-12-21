import emoji 

def main():
    stringtoemojize = get_input()
    if stringtoemojize != "":
        print(get_emojized_value(stringtoemojize))
    else:
        print("No input detected")


def get_input():
    return (input("Input: "))

def get_emojized_value(text):
    return emoji.emojize(text, language="alias")

if __name__ == "__main__":
    main()