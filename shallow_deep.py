import copy

original = [[1, 2], [3, 4]]

# Deep copy
deep = copy.deepcopy(original)

deep[0][0] = 100

print("Original:", original)
print("Deep:", deep)


# Shallow copy
original = [[1, 2], [3, 4]]

shallow = copy.copy(original)

shallow[0][0] = 100

print("Original:", original)
print("Shallow:", shallow)