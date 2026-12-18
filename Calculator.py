#calculator
def add(x,y):
    return x + y
def subtraction(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    if y==0:
        return "Error! can't divided by zero"
    return x / y

#selection of operator
print("select operation")
print("1. add(+)")
print("2. subtract(-)")
print("3. multiply(*)")
print("4. divide(/)")

choice=input("Please select your choice (1/2/3/4): ")

if choice in ('1','2','3','4'):
    num_1=int(input("Please enter your first number: "))
    num_2=int(input("Please enter your second number: "))
    if choice=='1':
        print("Result:",num_1 + num_2)
    elif choice=='2':
        print("Result:",num_1 - num_2)
    elif choice == '3':
        print("Result:",num_1 * num_2)
    elif choice == '4':
        print("Result:", num_1 / num_2)
    else:
        print("please enter valid input")
