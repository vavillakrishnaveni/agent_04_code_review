
import os

password = "admin123"

def calculate(a,b):
    result=a+b
    print("Result:",result)
    return result

def divide(a,b):
    return a/b

def get_user():
    name = input("Enter name: ")
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return query

calculate(10, 20)
print(divide(10, 0))
