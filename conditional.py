x = 3
if x>5:
    print('x is greater than 5')

else:
    print("x is less than or equal to 5")

score = 85
if score>=90:
    print('grade A')
elif score>=80:
    print("grade b")
elif score>=70:
    print("grade c")
elif score>=60:
    print("grade d")
elif score>=50:
    print("grade e")
elif score>=40:
    print("grade f")
else:
    print("failed")

age = int(input("Enter your age: "))
if age >= 18:
    if age < 21:
        print('you can drink alcohol')
    else:
        print("you can enter and drink alcohol")
else:
    print("you cannot enter")

x = 7
if x>5 and x<10:
    print("x is between 5 and 10")

if x<5 or x>10:
    print("x is either less than 5 or greater than 10")

if not (x == 7):
    print("x is not 7")