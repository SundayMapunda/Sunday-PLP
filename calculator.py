first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))
operation = input("Enter operation: ")

if operation == '+':
	result = first_number + second_number
	print(f"{first_number} + {second_number} = {result}")
elif operation == '-':
	result = first_number - second_number
	print(f"{first_number} - {second_number} = {result}")
elif operation == '/': 
    if second_number == 0:
        print("Error: you can not divide number by zero")
    else:
        result = first_number / second_number
        print(f"{first_number} / {second_number} = {result}")
elif operation == '*':
	result = first_number * second_number
	print(f"{first_number} * {second_number} = {result}")
else:
    print("Invalid operation please check and try again")

