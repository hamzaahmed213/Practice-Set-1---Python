# Find the Missing Number ⭐⭐⭐

l = [1, 2, 3, 5, 6]
j = 1
for i in range(0 , len(l)):
    if  l[i] == j:

        j+=1

    else:
        print("Missing Number:",j)
        break

    