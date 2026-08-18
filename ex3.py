# Write a function to check whether a string is a palindrome.

def palindrome(letter):
    return letter == letter[::-1]

word = input("Enter your letter :")

if palindrome(word):
    print("palindrome letter ") 
else:
    print("not palindrome letter")