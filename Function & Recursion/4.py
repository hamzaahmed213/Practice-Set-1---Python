# Sum of Digits Using Recursion ⭐⭐⭐

def sum(n):
    if n == 0:
        return 0

    return n % 10 + sum(n // 10)

n = int(input("Enter a number: "))
print(sum(n))