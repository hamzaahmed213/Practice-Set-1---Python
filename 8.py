# Create a dictionary containing 5 students and their marks. Print the student with the highest marks.

dic = {
    "harry":67,
    
    "athar":55,
    "faiz":69
}
name = ''
highest =0
for key,value in dic.items():
    if value > highest:
        highest = value
        name = key

print(name,highest)
