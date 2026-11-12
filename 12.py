# Write a function that returns the second-largest number in a list.
s = [1,2,3,4,5,6,7,8,9]
def second_largest(s):
    largest = float('-inf')
    sec_larg = float('-inf')
    for i in range(len(s)):
        if s[i] > largest:
            sec_larg = largest
            largest = s[i]

        elif s[i] > sec_larg and s[i] < largest:
            sec_larg = s[i]

    return(sec_larg,largest)

print(second_largest(s))