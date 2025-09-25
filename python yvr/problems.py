  # # 1)
# a = int(input("Enter (a): "))
# b = int(input("Enter (b): "))
# def mul_numbers(a, b):
#     return a * b
# print(f"The multiplication of {a} and {b} is:",mul_numbers(a, b))

# # 2)
# def even_odd():
#     num = int(input("Enter an integer: "))
#     if num % 2 == 0:
#         print(f"{num} is even.")
#     else:
#         print(f"{num} is odd.")
# even_odd()

# # 3)
# n = int(input("Enter a number: "))
# def factorial():
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result
# print(factorial())

# # 4)
# n1 = int(input("Enter 1st number: "))
# n2 = int(input("Enter 2nd number: "))
# n3 = int(input("Enter 3rd number: "))
# def largest_of_three(a,b,c):
#     if a>=b and a>=c:
#         return a
#     elif b>=a and b>=c:
#         return b
#     else:
#         return c
# print(largest_of_three(n1,n2,n3))

# # 5)
# str =input("enter string")
# def reverse_string(s):
#     return s[::-1]
# print (reverse_string(str))

# #6)
# word=input("Enter your name: ")
# def count_vowels(word):
#     vowels= "aeiouAEIOU"
#     count=0
#     for char in word:
#         if char in vowels:
#             count+=1
#     return count
# print(count_vowels(word))

def square (x):
    return x*x 
numbers =[1,2,3,4,5]
squared = list (map(square,numbers))
print(squared)
 
 
def is_even(x):
    return x % 2 == 0
numbers = [1,2,3,4,5,6]
even_numbers = list (filter(is_even, numbers))
print(even_numbers)


from functools import reduce 
def add (x,y):
    return x+y
numbers =[ 1,2.3,4,5]
sum_numbers = reduce(add,numbers)
print(sum_numbers)