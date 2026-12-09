
#List vs Tuple
#LIST is mutable whereas tuple are immutable
# Dictionary vs Set
# Dictionary stores key-value pairs whereas set stores only unique values with no
#keys
# Shallow Copy vs Deep Copy
#A deep copy duplicates everything and the copy is independent whereas shallow
# copy creates new outer object but nested inside are shared with original.
# is vs ==
# is is to check if two variables point to same object in memory but == checks if two
# values are equal.
# append() vs extend()
# append() adds the passed arguments as a single element whereas extend adds
# each item of the iterable separately.

# Find top occurring element in a list.
Input: [1,2,2,3,3,3,4]
Output: 3
s = [1, 2, 2, 3, 3, 3, 4]
freq = {}
for x in s:
if x in freq:
freq[x] = freq[x] + 1
else:
freq[x] = 1
top = None
top_count = 0
for x in freq:
if freq[x] > top_count:
top_count = freq[x]
top = x


#Find missing number from array.
Input: [1,2,3,5]
Output: 4
arr = [1, 2, 3, 5]
count = 0
total = 0
for x in arr:
count = count + 1
total = total + x
n = count + 1
expected = 0
for i in range(1, n + 1):
expected = expected + i
print(expected - total)
