x = 10  # global — available everywhere

def my_function():
    y = 20  # local — only inside this function
    print(x)  # ✅ can access global
    print(y)  # ✅ can access local

my_function()
print(x)  # ✅ works
print(y)  # ❌ ERROR — y is dead after function ends!