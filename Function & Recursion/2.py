# Find Maximum ⭐
def find_max(a,b,c):
    if a > b and a > c:
        print(f"{a} is largest")
    elif b > a and b > c:
        print(f"{b} is largest")
    elif c > a and c > b:
        print(f"{c} is largest")
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))

find_max(a,b,c)