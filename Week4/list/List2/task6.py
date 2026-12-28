# Question 6 - Remove an Item

def remove_item(items, item):
    items.remove(item)
    return items


items = ["Pen", "Pencil", "Eraser", "Notebook"]

updated = remove_item(items, "Eraser")
print("Final list:", updated)
