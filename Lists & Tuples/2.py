# Remove Duplicates ⭐

l = [1, 2, 2, 3, 4, 4, 5]
i = 0
my_dic = {}

while(i < len(l)):
    my_dic[l[i]] = l[i]
    i+=1
result = list(my_dic.keys())
print(result)