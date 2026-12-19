upper_case = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
def main():
    variable_name = get_input()       
    print(convert(variable_name))

def get_input():
    variable_name = input("camelCase: ")
    return variable_name

def convert(variable_name):
    if variable_name == "":
        return ""
    else:
        converted_variable_name = variable_name[0].lower()
        for char in variable_name[1:]:
            if char in upper_case:
                converted_variable_name += "_" + char.lower()
            else:
                converted_variable_name += char
        return converted_variable_name

if __name__ == "__main__":
    main()