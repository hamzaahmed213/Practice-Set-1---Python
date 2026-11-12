	# Check whether a number is prime

a = int(input(""))
count= 0
if a <= 1:
    print("Not prime")
else:
     for i in range(1,a+1):
          if a%i ==0:
               count+=1

if count==2:
     print("Prime")
else:
     print("Not prime")