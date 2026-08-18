# Write a function to calculate the sum of all elements in a list

def lst_sum(lst):
    sum=0
    for ele in lst:
        sum += ele
    return sum

print(lst_sum([1,2,3,4,5]))