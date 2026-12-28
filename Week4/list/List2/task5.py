# Question 5 - Shopping Cart

def add_item(cart, item):
    cart.append(item)
    return cart


cart = ["Rice", "Oil", "Sugar"]

add_item(cart, "Salt")
add_item(cart, "Milk")

print("Final cart:", cart)
