# Problem-8: Factorial Using Recursion
# Write a function to return the factorial of a number, used in data science combinations calculation.
#
# Input: 5
#
# Output: 120
#
# Hint: Base case is 0! = 1, then recurse.
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
A=5
print(factorial(A))