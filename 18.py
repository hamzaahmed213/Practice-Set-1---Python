# Find the missing number from a list containing numbers from 1 to N.
n = 10
lst = [1, 2, 3, 5, 6, 8, 9]

temp = []

for i in range(1,n+1):
    temp.append(i)

for i in temp:
    if i not in lst:
        print(f"{i} is missing from list")