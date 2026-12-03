#Prompts the user for an arithmetic expression
expression = input("Enter an arithmetic expression :").strip()

#Get inputs
inputs = expression.split()
a = int(inputs[0])
op = inputs[1]
b = int(inputs[2])

#Calculates and outputs the result as a floating-point value formatted to one decimal place.
match op:
    case "+":
        output = a + b
    case "-":
        output = a - b
    case "*":
        output = a * b
    case "/":
        output = a / b

print(f"{output:.1f}")

