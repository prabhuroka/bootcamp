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
