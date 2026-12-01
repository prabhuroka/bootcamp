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

#Mostly asked question::First non repeating character (CODe from 1-11 & then 24-28)
for char in input1:     ##LOOP to check the string
    if dict1[char] == 1:
        print(char)
        break
input = "aabcccccaaa"
output = "a2b1c5a3"    #String Compression into some kind of count for repeating character continously

compressed = []
count = 1
for i in range(1,len(input)):
    if input[i] == input[i-1]:
        count += 1
    else:
        compressed.append(input[i-1] + str(count))
        count = 1

compressed.append(input[-1] + str(count))
print(compressed)
