expression = input("Expression: ").strip()
x, y, z = expression.split(" ")
x = float(x)
z = float(z)
answer = 0.0
division_by_zero = False
if y == "+":
    answer = x + z
elif y == "-":
    answer = x - z
elif y == "*":
    answer = x * z
elif y == "/":
    if z == 0:
        division_by_zero = True
    else:        
        answer = x / z

if division_by_zero:
    print("Error: Division by zero is not allowed.")
else:
    print(f"{answer:.1f}")