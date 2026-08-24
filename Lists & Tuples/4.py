# Rotate a List ⭐⭐

l = [10, 20, 30, 40]
k = 1

k= k% len(l)

l = l[-k:] + l[:-k]
print(l)
