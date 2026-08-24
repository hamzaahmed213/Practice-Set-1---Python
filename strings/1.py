# Count a Character ⭐

st = input("Enter a string: ")
c = input("Enter a character: ")
count = 0
for i in range(0, len(st)):
    if st[i] == c:
        count+=1


print(f"{c} appeared {count} times in {st}")