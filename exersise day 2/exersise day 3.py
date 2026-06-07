def add (a,b):
      return a+b

def subtreact(a,b):
    return a-b

def multiply (a,b):
    return a * b

def divide  (a,b):
    if b !=0:
        return a / b
    else:
        return "divison by zero is not allowed"
while True:
    print("menu")
    print("1.Add")
    print("2.sub")
    print("3.multi")
    print("4.Divison")
    print("5.Exit")

    choice = input("enter your choice:")
    if choice == "5":
        print("exiting program")
        break
    num1= float(input("Enter your first number"))
    num2= float(input("Enter your second number"))

    if choice== "1":
      print ("result:",add(num1,num2))
    elif choice== "2":
      print ("result:",subtreact(num1,num2))
    elif choice== "3":
      print ("result:",multiply(num1,num2))
    elif choice== "4":
      print ("result:",divide(num1,num2))
    else:
      print("invalid num pleas try again ")
