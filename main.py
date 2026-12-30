import numpy as np

energy = 5

card_cost = np.array([1, 2, 3, 1])
card_damage = np.array([6, 13, 20, 5])

efficiency = card_damage / card_cost

print("Energy:", energy)
print("Card cost:", card_cost)
print("Card damage:", card_damage)
print("Efficiency:", efficiency)

# Global damage multiplier
multiplier = 2

new_damage = card_damage * multiplier
new_efficiency = new_damage / card_cost

# Array inspection
print("Data type:", type(card_damage))
print("Element type:", card_damage.dtype)
print("Shape:", card_damage.shape)
print("Dimensions:", card_damage.ndim)

# Model output
print("New damage:", new_damage)
print("New efficiency:", new_efficiency)

# Find the highest efficiency
best_index = np.argmax(new_efficiency)

print("Best index:", best_index)
print("Best efficiency:", new_efficiency[best_index])