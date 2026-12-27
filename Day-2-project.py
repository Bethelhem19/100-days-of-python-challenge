#tip calculator
print("Welcome to the tip calculator!")
bill=float(input("What was the total bill? $"))
tip=int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people=int(input("How many people do u want to split the bill? "))
bill_with_tip=bill*(1+(tip/100))
print(bill_with_tip)
bill_per_person=bill_with_tip/people
round(bill_per_person,2)
print(f"Each person should pay: ${bill_per_person:.2f}")