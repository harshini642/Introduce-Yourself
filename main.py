# Write a Python program that takes a name as an input from the user and then creates a function
#  that accepts the same name as a parameter and introduces the user.


def intro(name):
    return f"My name is {name}"
x=str(input("Enter Your Name:"))
print(intro(x))