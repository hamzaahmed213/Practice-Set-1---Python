# Find the common elements between two lists without duplicates.
l1 = [1,2,3,4,5,6,7,8,9]
l2=[2,4,5,8,6,10,12,14]
common = []

for i in l1:
    if i not in l2:
        common.append(i)

print(common)
