print("welcome to the rollercoaster!")
height =int(input("What is your height in cm? "))
if height>=120:
    print("You can ride the rollercoaster!")
    age=int(input("what is your age?"))
    if age<=18:
        print("please pay 7$")
    else:
        print("please pay 12$")
else:
    print("you can't ride the rollercoaster!")
    #odd or even
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("This is an even number.")
else:
    print("This is an odd number.")
#BMI Calculator
height= float(input("please enter your height in m:"))
weight= float(input("please enter your weight in kg:"))
bmi= round(weight/height**2)
if bmi<18.5:
    print(f"your bmi is {bmi}, you are underweight.")
elif bmi<25:
    print(f"your bmi is {bmi}, you have a normal weight.")
elif bmi<30:
    print(f"your bmi is {bmi}, you are overweight.")
elif bmi<35:
    print(f"your bmi is {bmi}, you are obese.")
else:
    print(f"your bmi is {bmi}, you are clinically obese.")

print("welcome to the rollercoaster!")
height =int(input("What is your height in cm? "))
if height>=120:
    print("You can ride the rollercoaster!")
    age=int(input("what is your age?"))
    if age<12:
        bill=5
        print("please pay 5$")
    if age<=18:
        bill=7
        print("please pay 7$")
    else:
        bill=12
        print("please pay 12$")
        wants_a_photo=input("Do you want a photo taken? Y or N.")
        if wants_a_photo=="Y":
            bill+=3
        print(f"your final bill is {bill}$")
else:
    print("you can't ride the rollercoaster!")
    # Logic for leap year
year = int(input("Which year do you want to check? "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap year.")
        else:
            print("Not leap year.")
    else:
        print("Leap year.")

# pizza order program
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L ")
if size == "S":
    bill = 15
elif size == "M":
    bill = 20
else:
    bill = 25
wants_pepperoni = input("Do you want pepperoni? Y or N ")
if wants_pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3
wants_extra_cheese = input("Do you want extra cheese? Y or N ")
if wants_extra_cheese == "Y":
    bill += 1   
print(f"Your final bill is: ${bill}.")

# love calculator
print("Welcome to the Love Calculator!")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")
combined_string = name1 + name2
lower_case_string = combined_string.lower()
t = lower_case_string.count("t")
r = lower_case_string.count("r")
u = lower_case_string.count("u")
e = lower_case_string.count("e")
true = t + r + u + e
l = lower_case_string.count("l")
o = lower_case_string.count("o")
v = lower_case_string.count("v")
e = lower_case_string.count("e")
love = l + o + v + e
love_score = int(str(true) + str(love))
print(f"Your love score is: {love_score}")
