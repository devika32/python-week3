def factorial(n):
    if n == 1:        # base case — stop here!
        return 1
    return n * factorial(n-1)  # calls itself!

print(factorial(5))