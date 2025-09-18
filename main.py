# Generate data
from pyscript import display


def generating_data():
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    school = input("Enter your school: ")

    display(f"My name is {name}, I am {age} years old from {school}.", target="div1")