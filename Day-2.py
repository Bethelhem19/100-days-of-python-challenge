#string
print("Hello"[0])
print("123"+ "345")
#Integers
print(123 + 345)
print(123_456_789)
#floats : with decimal point
print(3.14)
#Booleans:True or False

num_char=len(input("what is your name?"))
#print("your name has" + num_char + "characters.")
print(type(num_char))  

num_char=len(input("what is your name?"))
new_num_char=str(num_char)
print("your name has " + new_num_char + " characters.")

#code challenge
two_digit_number=input("Type a two digit number:")
print(type(two_digit_number))
first_digit=two_digit_number[0]
second_digit=two_digit_number[1]
result=first_digit+ second_digit
print(result)
result=int(first_digit) + int(second_digit)
print(result)
print(3 * 3 + 3 / 3 - 3)

#BMI Calculator
height=input("enter your height in m:")
weight=input("enter your weight in kg:")
print(height)
print(weight)
#bmi=weight/height**2
print(type(height))
bmi=int(weight)/float(height)**2
print(bmi)
bmi_as_int=int(bmi)
print(bmi_as_int)

print(round(8/3))
print(round(8/3,2))
print(8//3)
print(type(8//3))
result=4/2
result/=2
print(result)

score=0
height=1.8
isWinning=True
#f-string
print(f"your score is {score}, your height is {height}, and you are winning: {isWinning}")

#Life in weeks
age=input("What is your current age?")
age_as_int=int(age)
years_remaining=90-age_as_int
days_remaining=years_remaining*365
weeks_remaining=years_remaining*52
months_remaining=years_remaining*12
print(months_remaining)
message=f"You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left."
print(message)
age=12
print("you are"+age+"years old")