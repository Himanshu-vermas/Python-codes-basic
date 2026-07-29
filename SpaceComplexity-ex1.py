# Sum of first n number

import tracemalloc as tm
#functions
# Solution 1

# def sumOfN(n):
#     sum =0
#     for i in range(1, n+1):
#         sum = sum + i
#     return sum

def sumOfN(n):
    return int((n*(n+1))/2)
    

# programs 
tm.start()
x= sumOfN(5)

print(x)
print(tm.get_traced_memory())
tm.stop()

# output

# (472, 792)
# 472 ->>>  current memory  (Is time kitni memory use ho rahi hai)
# 792 ->>>>>> peak memory  (Program chalne ke dauran maximum kitni memory use hui)