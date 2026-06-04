def add_item(name, price, quantity=1):  # default quantity is 1
    print(f"Added {quantity} {name} at ₹{price}")

add_item("Apple", 50)       # quantity defaults to 1
add_item("Cake", 30, 3)     # quantity = 3