def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    return x/y

print("Please select operation")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

def operation():
    user_input = int(input("Please enter option 1/2/3/4"))
    num1 = int(input("Please enter 1st number"))
    num2 = int(input("Please enter 2nd number"))
    if user_input == 1:
        return add(num1,num2)
    
    if user_input == 2:
        return subtract(num1,num2)
    
    if user_input == 3:
        return multiply(num1,num2)
    
    if user_input == 4:
        return divide(num1,num2)
    
print(operation())

