#Count frequency of elements in a list using a dictionary.

s = [1, 2, 2, 3, 3, 3]
freq = {}
for x in s:
if x in freq:
freq[x] = freq[x] + 1
else:
freq[x] = 1
print(freq)

#Find the key having the maximum value.

d = {"A": 100, "B": 500, "C": 300}
max_key = None
max_val = None
for key in d:
if max_val is None or d[key] > max_val:
max_val = d[key]
max_key = key
print(max_key)

#Reverse a dictionary.
Example: {“a”:1,“b”:2}
Output: {1:“a”,2:“b”}
d = {"a": 1, "b": 2}
rev = {}
for key in d:
rev[d[key]] = key
print(rev)
