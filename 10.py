# Remove duplicate elements from a list without using set().

l = [1,2,4,2,4,5,6,21,21,4,5,2,1,4]
t = []
count=0
for i in range(len(l)):
    duplicate = False

    for a in range(len(t)):
        if l[i] == t[a]:
            count+=1
            duplicate = True
            break

    if duplicate == False:
        t.append(l[i])

print(t, count)