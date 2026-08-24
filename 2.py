# Count Lines, Words & Characters ⭐

with open("text.txt", "r") as file:
    data = file.read()

character = len(data)
words = len(data.split())
lines = len(data.splitlines())

print(f"Character:{character}\nWords:{words}\nLines:{lines}")