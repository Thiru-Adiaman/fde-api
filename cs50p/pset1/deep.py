import re
answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip()
answer =re.sub(r"[^a-zA-Z0-9]", "", answer)
if answer == "42" or answer == "fortytwo":
    print("Yes")
else:
    print("No")