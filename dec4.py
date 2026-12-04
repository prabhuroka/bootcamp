###Reverse a String
    s = "hello”
    result = ""
    for ch in s:
        result = ch + result
     print(result)
 
#Check if a String is a Palindrome
    s = input("Enter word“)
    reverse = ""
    for ch in s:
        reverse = ch + reverse

    if s == reverse:
        print(“Is palindrome”)
    else:
        print(“Is not palindrome”)

#Merge Two Dictionaries
d1 =  {'a': 1, 'b': 2}
d2 ={'b': 3, 'c': 4}
result = {}
    for key in d1:
        result[key] = d1[key]
    for key in d2:
        result[key] = d2[key]
   print(result)
