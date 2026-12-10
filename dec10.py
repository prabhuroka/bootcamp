#Find factorial using for loop.
n = 5
fact = 1
for i in range(1, n + 1):
fact = fact * i
print(fact)

#Find all prime numbers between 1 and 100.
for num in range(2, 101):
is_prime = True
for i in range(2, num):
if num % i == 0:
is_prime = False
break
if is_prime:
print(num, end=" ")

#Print multiplication table of a given number.
num = 5
for i in range(1, 11):
print(num, "x", i, "=", num * i)

#Generate Fibonacci series up to N terms.
n = 8
a = 0
b = 1
for i in range(n):
print(a, end=" ")
c = a + b
a = b
b = c
