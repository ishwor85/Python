# Question 3 - City Management

def update_cities(cities):
    cities.insert(2, "Chitwan")   
    cities.remove("Lalitpur")     
    print("Final list:", cities)  


cities = ["Kathmandu", "Pokhara", "Lalitpur", "Bhaktapur"]
update_cities(cities)
