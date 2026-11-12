# Check whether a string is a palindrome.

string = "alla"
temp=""

for i in string:
    temp = i + temp

if temp==string:
    print("Palindrome")
else:
    print("Not palindrome")