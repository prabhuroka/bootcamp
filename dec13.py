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
