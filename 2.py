# Count the number of vowels in a given string.

string = "programming"
temp = ""
count=0

for i in range (len(string)):
    if string[i] in "aeiou":
        count+=1
        temp = temp+ string[i]

print(count,temp)