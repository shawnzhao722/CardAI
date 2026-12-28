import numpy as np

energy = 5

card_cost = np.array([1, 2, 3, 1])
card_damage = np.array([6, 13, 20, 5])

efficiency = card_damage / card_cost

print("Energy:", energy)
print("Card cost:", card_cost)
print("Card damage:", card_damage)
print("Efficiency:", efficiency)