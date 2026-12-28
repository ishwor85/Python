# Question 19 - Simple List Management Function

def manage_list(items):
    items.append("Orange")       
    items.insert(1, "Grapes")    
    items.remove("Banana")     
    items.pop()                  
    print("Final list:", items) 
    print("Number of remaining items:", len(items))  


items = ["Apple", "Banana", "Mango"]
manage_list(items)
