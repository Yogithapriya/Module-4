list1 = [1, 3, 5]

try:
    list1.get(0)
except AttributeError:
    pass

print(list1)
