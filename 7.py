# Write a function that accepts a number and returns its factorial.

def fact(a):
    if a==0 or a==1:
        return 1
    return a*fact(a-1)

a= int(input("Enter:"))
print(fact(a))
