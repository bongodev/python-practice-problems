#Write a function that takes 1 number as argument. The function should return “Fizz” if the number is divisible by 3,
# the function should return “Buzz” if the number is divisible by 5, the function should return “FizzBuzz” if the number
# is divisible by both 5 and 3, otherwise return “Not a Fizz-buzz number”

def calculate(num):
    if num%3==0 and num%5==0:
        return "FizzBuzz"
    elif num%5==0:
        return "Buzz"
    elif num%3==0:
        return "Fizz"
    else:
        return "Not a Fizz-buzz number"


print(calculate(20))