#Using built in python functions 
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
 
#Anagram
s1 = "listen"
s2 = "silent"
print(sorted(s1) == sorted(s2)) 

# Missing number
arr = [1, 2, 3, 5]
n = len(arr) + 1
print(n * (n + 1) // 2 - sum(arr))

# Top occurring element

python
lst = [1, 2, 2, 3, 3, 3, 4]
freq = {}
for x in lst:
    freq[x] = freq.get(x, 0) + 1
print(max(freq, key=freq.get))  
