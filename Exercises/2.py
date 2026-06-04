#Write a function called order_food
#that takes:
#- food name
#- quantity (default = 1)
#Print: "Ordered 2 Biryanis" or "Ordered 1 Mandhi"

def order_food(food_name,quantity=1):
    print(f"You ordered {quantity} {food_name}")
   
order_food("Biryanis",2)
order_food("Mandhi")