	# Calculate the sum and average of all elements in a list.

l = [1,2,3,4,5,6,7,8,9,10]
sum = 0

for i in range(len(l)):
    sum=sum+l[i]
avg = sum/len(l)
print(sum,avg)