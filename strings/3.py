# Palindrome ⭐⭐

st = "hamza"

check = ""

i = len(st) - 1

while (i>=0):
    check += st[i]
    i-=1

if check == st:
    print("palindrome")
else:
    print("not palindrome")