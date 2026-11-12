	# Reverse a string without using [::-1].

string = 'hamza'
rev= '' 
# for i in range(len(string),0):
# 	rev = rev+string(i)

for i in string:
    rev = i+rev

print(rev)
	