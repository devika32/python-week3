x = 10

def change():
    global x    # tell Python — use the global x
    x = 99

change()
print(x)  # 99 — changed!