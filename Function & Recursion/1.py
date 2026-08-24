# Even or Odd ⭐

def checknum(n):
    if n%2 == 0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

n = int(input("Enter A Number: "))
checknum(n)