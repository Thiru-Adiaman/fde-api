lst_answers = ["42", "fortytwo", "forty-two"]
answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip().replace(" ", "")
if answer in lst_answers:
    print("Yes")
else:
    print("No")