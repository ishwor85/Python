#Shopping bill
def shopping_bill(price, quantity, discount):
    total_price = price * quantity
    discount_amount = total_price * discount / 100
    final_amount = total_price - discount_amount

    return final_amount


price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount (%): "))

print("Final Amount:", shopping_bill(price, quantity, discount))