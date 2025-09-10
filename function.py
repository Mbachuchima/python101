def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Alice")

def add (a, b):
    return a + b
result = add(3, 5)
print(result)

def greet(name='dayo'):
    print(f"Hello, {name}!")
print(greet())
print(greet("Tolu"))

def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")
introduce("John", 30)