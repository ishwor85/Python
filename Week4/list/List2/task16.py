# Question 16 - Product Price Update

def update_prices(prices):
    prices[1] = 800      
    prices.append(1500)  
    prices.remove(1200)  
    return prices        


prices = [500, 750, 1200, 900]

final_prices = update_prices(prices)
print("Final prices:", final_prices)
