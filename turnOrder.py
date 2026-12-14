import random as rd

players=["Mara","Devon","Priya","Leo"]

rd.shuffle(players)
dealer=rd.choice(players)

print(f"{dealer} deals first")
