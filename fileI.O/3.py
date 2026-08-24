# Search for a Word ⭐⭐

with open("text.txt", "r") as file:
    data = file.read()

n = input("What you want to search: ")

if data.count(n) > 0:
    print("Word Found")
else:
    print("Not Found")