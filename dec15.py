#First non-repeating number
lst = [1, 2, 3, 4, 5, 1, 2, 3]
answer = None
for x in lst:
    if lst.count(x) == 1:
        answer = x
        break
print(answer) 

#Nth non-repeating number
lst = [1, 2, 3, 4, 5, 1, 2, 3]
N = 2
found = 0
answer = None
for x in lst:
    if lst.count(x) == 1:
        found += 1
        if found == N:
            answer = x
            break
print(answer) 
 
