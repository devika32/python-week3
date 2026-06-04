def multiply(*args):
    prod = 1
    for i in args:
        prod *= i
    return prod

print(multiply(1,2,3,4,5,6,7,8,9))