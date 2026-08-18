# Write a function to generate the multiplication table of a number.cs

def table(num):
    for i in range (1, 11):
        print(f"{num} X {i} = {num*i}")


num = int(input("Enter you number = "))
table(num)