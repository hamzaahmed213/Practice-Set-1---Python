# Find the largest and smallest elements in a list without using max() or min().

l = [4,3,5,5,7,8,3,23,5,6,34,32,65,756,323,3435]
largest=float('-inf')
smallest=float('inf')
for i in range(len(l)):
    if(largest < l[i]):
        largest = l[i]
    elif(smallest > l[i]):
        smallest = l[i]
        

print(largest,smallest)
    
