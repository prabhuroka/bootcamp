input1 = "swiss"

dict1 = {}

for char in input1:
    if char in dict1:
        dict1[char] = dict1[char] + 1
    else:
        dict1[char] = 1

print(dict1.items())

for d in dict1.keys():
    if dict1[d] == 1:
        print(dict1[d],d)

print('')

for d in dict1.keys():
    if dict1[d] > 1:
        print(dict1[d],d)
