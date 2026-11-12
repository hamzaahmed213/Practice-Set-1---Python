# Find the word that appears most frequently in a sentence.

sen = "My name is hamza i love to code hamza is my name and my friends call me hamza too and i really like hamza "

freq ={}

for i in  sen.split():
    if i in freq:
        freq[i] +=1
    else:
        freq[i] = 1

most = float('-inf')
letter = ""
for key,value in freq.items():
    if value> most:

        most = value
        letter = key

print(f"{letter} is most repeated value is {most}")