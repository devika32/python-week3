# With *args — unlimited parameters!
def add(*args):
    print(args)

add(1, 2)         # (1, 2)
add(1, 2, 3)      # (1, 2, 3)
add(1, 2, 3, 4, 5) # (1, 2, 3, 4, 5)