num = int(input("enter an interger "))
def check_number(n):
    if n%2 == 0:
        return('even')
    else:
        return("odd")

m = check_number(num)
print(m)

score = int(input("enter score "))
def get_grade(score):
    if score>=90:
        return("A")
    elif score>=75:
        return("B")
    elif score>=60:
        return("C")
    else:
        return("F")
scores = get_grade(score)
print(scores)

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))
operator = input('Enter operator (+, -, /): ')
def calculator(a,b,operator):
    if operator == "+":
        return a+b
    elif operator == "-":
        return a-b
    elif operator == "/":
        return a/b
    else:
        return("invalid command")
calcs = calculator(a,b,operator)
print(calcs)

    