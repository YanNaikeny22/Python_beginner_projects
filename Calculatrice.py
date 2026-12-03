print("Welcome to my calculator")

num1 = float(input("Enter your first number: "))
operator = input("Choose an operation (+,-,*,/): ")
num2 = float(input("Enter your second number: "))

if operator == "+":
    result = num1 + num2
    print("The answer is: ", result)

elif operator == "-":
      result = num1 - num2
      print("The answer is: ", result)


elif operator == "*":
      result = num1 * num2
      print("The answer is: ", result)

elif operator == "/":
    if num2 != 0:
      result = num1 / num2
      print("The answer is: ", result)
    else:
        print("You cannot divide by zero!")


else:
    print("invalid operation. Please use +, -, * or /.")
