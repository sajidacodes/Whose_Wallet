import random
names = input("Welcome to 'whose wallet?'\nYou will give me a list of names, and I will pick a person to pay\nIf you're ready, enter the names separated by a comma.\n").split(", ") 
print(f"Please ask {random.choice(names)} to take out his wallet, dinner is on him")

