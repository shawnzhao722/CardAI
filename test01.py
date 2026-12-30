import copy
original_state = {
    "energy": 5,
    "damage": 0,
    "hand": ["A", "B", "C"]
}

state_1 = copy.deepcopy(original_state)
state_2 = copy.deepcopy(original_state)

state_1["energy"] -= 1
state_1["damage"] += 6
state_1["hand"].remove("A")

state_2["energy"] -= 2
state_2["damage"] += 13
state_2["hand"].remove("B")

print(original_state)
print(state_1)
print(state_2)