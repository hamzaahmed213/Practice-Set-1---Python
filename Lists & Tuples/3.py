# Find the Second Largest ⭐⭐

l = [10, 5, 20, 8, 20, 15]
largest = l[0]
second_largest = l[0]

for i in range (0, len(l)):
    if l[i] > largest:
        second_largest = largest
        largest = l[i]

    elif l[i] > second_largest and l[i] != largest:
        second_largest = l[i]


print(f"Largest: {largest} and second largest:{second_largest}")