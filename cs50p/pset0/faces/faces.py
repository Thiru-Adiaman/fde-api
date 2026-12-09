def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")  
    return text

def main():
    text = input("Enter your text: ")
    print(convert(text))

main()