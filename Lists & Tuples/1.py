# Find the Largest Element ⭐

l1 = [10, 5, 25, 8, 15]
largest = l1[0]
for num in range(0, len(l1)):
    if largest < l1[num]:
        largest = l1[num]

print(largest)
