def add(x,y,):
	return x+y

def subtract(x,y):
	return x-y

def multiply(x,y):
	return x*y

def divide(x,y):
	if y == 0:
		return "Cannot divide by 0."
	return x/y

print("Welcome to The Simple Calculator")
print("Select operation:")
print("1: Add")
print("2: Subtract")
print("3: Multiply")
print("4: Divide")

userInput = input("Enter choice:")

value1  = float(input("Enter first value: "))
value2 = float(input("Enter second value: "))

if userInput  == '1':
	print("Sum = ", add(value1, value2))
elif userInput == '2':
	print("Difference = ", subtract(value1, value2))
elif userInput == '3':
	print("Product = ", multiply(value1, value2))
elif userInput == '4':
	print("Quotient = ", divide(value1, value2))
else:
	print("Invalid option input") 
