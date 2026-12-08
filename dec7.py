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
