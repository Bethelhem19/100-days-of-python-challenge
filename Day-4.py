import random

random_integer=random.randint(1,10)
print(random_integer)
random_float=random.random()
print(random_float)

#Virtual coin toss program
test_seed=int(input("Create a seed number: "))
random.seed(test_seed)
random.seed=random.randint(0,1)
if random.seed==1:
    print("Head")
else:
    print("Tail")

state_of_amherica=["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"]
print("States of America:", state_of_amherica[6])

# Who will pay the bill program
names = ["Alice", "Bob", "Charlie", "David", "Eve"]
random_index = random.randint(0, len(names) - 1)
print("Who will pay the bill?", names[random_index])

# Treasure map program
row1 = ["⬜️","⬜️","⬜️"]
row2 = ["⬜️","⬜️","⬜️"]
row3 = ["⬜️","⬜️","⬜️"]
map = [row1, row2, row3]
print(f"{row1}\n{row2}\n{row3}")
position = input("Where do you want to put the treasure? ")

horizontal = int(position[0])
vertical = int(position[1])

map[vertical - 1][horizontal - 1] = "❌"
map[vertical - 1][horizontal - 1] = "❌"
print(f"{row1}\n{row2}\n{row3}")








