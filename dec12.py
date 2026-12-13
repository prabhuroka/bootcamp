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
d = {"a": 1, "b": 2}
rev = {}
for key in d:
rev[d[key]] = key
print(rev)

#Merge two dictionaries.
d1 = {"a": 1}
d2 = {"b": 2}
merged = {}
for key in d1:
merged[key] = d1[key]
for key in d2:
merged[key] = d2[key]
print(merged)

#Count word frequency in a sentence using dictionary.
sentence = "python is good python is easy"
freq = {}
for w in sentence.split():
freq[w] = freq.get(w, 0) + 1
print(freq)
