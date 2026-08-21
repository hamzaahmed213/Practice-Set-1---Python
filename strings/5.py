# First Non-Repeating Character ⭐⭐⭐
# Input:
# aabbcde

st = "aabbcde"
my_dic = {}
i=0

while(i <len(st)):
    my_dic[st[i]] = st.count(st[i])
    i+=1

for char in st:
    if  my_dic[char] == 1:
        print(char)
        break