#Find all duplicate elements in a list.
s = [1, 2, 3, 2, 4, 5, 1]
dups = []
for i in s:
count = 0
for j in s:
if i == j:
count = count + 1
if count > 1 and i not in dups:
dups = du

#Rotate a list by K positions.
s = [1, 2, 3, 4, 5]
k = 2
k = k % len(s)
result = s[-k:] + s[:-k]
print(result)

#Find the intersection of two lists.
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
result = []
for x in a:
if x in b and x not in result:
result = result + [x]
print(result)

#Find the second largest number in a list.
lst = [10, 20, 5, 30, 25]
lst.sort()
print(lst[-2])
