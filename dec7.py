#Write a program to reverse a string without using slicing.

s = "python"
result = ""
for ch in s:
result = ch + result
print(result)

#Find the first non-repeating character in a string.

s = "programming"
answer = None
for i in s:
count = 0
for j in s:
if i == j:
count = count + 1
if count == 1:
answer = i
break
print(answer)

#Check if a string is a palindrome.
s = "madam"
if s == s[::-1]:
print(True)
else:
print(False)

#Count the frequency of each character in a string.
s = "hello"
freq = {}
for ch in s:
if ch in freq:
freq[ch] = freq[ch] + 1
else:
freq[ch] = 1
for ch in freq:
print(ch + ":" + str(freq[ch]), end=" ")

#Remove duplicate characters from a string while preserving order.
s = "programming"
result = ""
for ch in s:
if ch not in result:
result += ch
print(result)

#Remove duplicates from a list without using set().
s= [1, 2, 2, 3, 4, 4]
result = []
for x in s:
if x not in result:
result.append(x)
print(result)
