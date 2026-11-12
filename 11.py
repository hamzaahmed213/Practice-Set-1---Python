	# Count how many times each character appears in a string.

string = "Programming is good for future"
dic = {

}

for i in string:
    if i in dic:
        dic[i] +=1
    else:
        dic[i] = 1

for key,value in dic.items():
    print(key, ":", value)