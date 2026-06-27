import random

inventory = 100     # starting stock
s = 50              # reorder point
S = 100             # max stock

holding_cost = 0
shortage_cost = 0

for day in range(365):   # 1 fiscal year

    # Random demand (normal distribution)
    demand = int(random.gauss(20, 5))
    if demand < 0:
        demand = 0

    # Sell products
    if inventory >= demand:
        inventory -= demand
    else:
        shortage = demand - inventory
        shortage_cost += shortage * 8
        inventory = 0

    # Holding cost
    holding_cost += inventory * 2

    # Reorder if stock goes below s
    if inventory < s:
        order = S - inventory
        inventory += order
        print("Reordered:", order)

print("\nTotal Holding Cost =", holding_cost)
print("Total Shortage Cost =", shortage_cost)
print("Final Inventory =", inventory)