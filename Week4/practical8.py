#discount calculator
def calculate_discount(price, discount):
    percentage=price*discount/100
    discountprice=price-percentage
    return (f"Original price {price} and After discount {discountprice}")  
price=float(input("Enter the original price:"))
discount=float(input("Enter the discount percentage:"))
print (calculate_discount(price, discount))
    
    