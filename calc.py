operator = input("Enter an operater (+ _ * /) ")
num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    print(f"{operator} is not a vaild operator")

print(round(result, 3))