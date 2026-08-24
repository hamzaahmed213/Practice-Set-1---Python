# Character Frequency ⭐⭐

ch = "banana"
my_dic = {}
i = 0
while (i < len(ch)):
    my_dic[ch[i]] = ch.count(ch[i])
#     # print(f"{ch[i]} appeared {ch.count(ch[i])}")
    i+=1

print(my_dic)   