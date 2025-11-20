# Module 7 Assignment: Organizing Data with Lists and Tuples
# TechElectronics Inventory Tracking System

# Welcome message
print("=" * 60)
print("TECHELECTRONICS INVENTORY TRACKING SYSTEM")
print("=" * 60)

# TODO 1: Create product tuples
# Each product is a tuple: (product_id, name, price, quantity, category)
# Create at least 5 product tuples
# Example: product1 = ("P001", "Smartphone X", 799.99, 10, "Mobile Phones")
product1 = ("P001", "Smartphone Pro", 799.99, 10, "Mobile Phones")
product2 = ("P002", "Laptop Pro", 999.99, 15, "Laptops")
product3 = ("P003", "Digital Camera", 599.99, 7, "Cameras")
product4 = ("P004", "Laptop Basic", 799.99, 5, "Laptops")
product5 = ("P005", "Film Camera", 399.99, 10, "Cameras")

# TODO 2: Create an inventory list containing all product tuples
# Example: inventory = [product1, product2, ...]
inventory = [product1, product2, product3, product4, product5]

# TODO 3: Display all products
# Use a print statement to show each product in the inventory
print("\nCurrent Inventory:")
print("-" * 60)
# Add your code here to display all products
for product in inventory:
    print(f"Product ID: {product[0]}, Product name: {product[1]}, Price: {product[2]}, Quantity: {product[3]}, Category: {product[4]}")
# TODO 4: Access specific elements
# Use indexing to:
# - Get and display the first product (store in first_product)
# - Get and display the last product (store in last_product)
# - Get and display the third product's name only (store in third_product_name)
# - Get and display the second product's price and quantity (store in second_price, second_quantity)
first_product = inventory[0]
last_product = inventory[-1]
third_product_name = inventory[2][1]
second_price, second_quantity = inventory[1][2], inventory[1][3]
print("\n\nAccessing Specific Products:")
print("-" * 60)
# Add your code here
print(f"First Product: {first_product}")
print(f"Last Product: {last_product}")
print(f"Third Product's Name: {third_product_name}")
print(f"Second Product's Price and Quantity: {second_price}, {second_quantity}")
# TODO 5: Use slicing to get subsets
# - Get and display the first 3 products (store in first_three)
# - Get and display products from index 2 to 4 (store in middle_products)
# - Get and display all products except the first one (store in all_except_first)
first_three = inventory[:3]
middle_products = inventory[2:5]
all_except_first = inventory[1:]
print("\n\nProduct Subsets Using Slicing:")
print("-" * 60)
# Add your code here
print("\nFirst 3 Products:")
for product in first_three:
    print(f"{product}")
print("\nProducts from Index 2 to 4:")
for product in middle_products:
    print(f"{product}")
print("\nAll Products Except The First One:")
for product in all_except_first:
    print(f"{product}")
# TODO 6: Add new products to inventory
# Create 2 new product tuples and add them to the inventory list
# Use the .append() method
product6 = ("P006", "Smartphone Basic", 499.99, 7, "Mobile Phones")
product7 = ("P007", "Laptop Ultra", 899.99, 12, "Laptops")
inventory.append(product6)
inventory.append(product7)
print("\n\nAdding New Products:")
print("-" * 60)
# Add your code here
for product in inventory:
    print(f"{product}")
# TODO 7: Remove a product
# Remove the product at index 2 using .pop()
# Display what was removed and show the updated inventory
removed_product = inventory.pop(2)
print("\n\nRemoving a Product:")
print("-" * 60)
# Add your code here
print(f"Removed Product: {removed_product}")
print("Updated Inventory:")
for product in inventory:
    print(f"{product}")

# TODO 8: Insert a product at a specific position
# Create a new product tuple and insert it at index 1
# Use the .insert() method
product8 = ("P008", "Smartphone Ultra", 699.99, 3, "Computers")
inventory.insert(1, product8)
print("\n\nInserting a Product:")
print("-" * 60)
# Add your code here
for product in inventory:
    print(f"{product}")
# Recalculate TODOs 4-5
first_product = inventory[0]
last_product = inventory[-1]
third_product_name = inventory[2][1]
second_price, second_quantity = inventory[1][2], inventory[1][3]
first_three = inventory[:3]
middle_products = inventory[2:5]
all_except_first = inventory[1:]


# TODO 9: Create category lists
# Create separate lists for different categories
# For example: mobile_phones = [], laptops = [], audio = []
# Go through your inventory and add products to appropriate category lists
mobile_phones = []
for product in inventory:
    if product[4] == "Mobile Phones":
        mobile_phones.append(product)
laptops = []
for product in inventory:
    if product[4] == "Laptops":
        laptops.append(product)
cameras = []
for product in inventory:
    if product[4] == "Cameras":
        cameras.append(product)

print("\n\nProducts by Category:")
print("-" * 60)
# Add your code here
print("Mobile Phones:")
for item in mobile_phones:
    print(f"{item}")
print("Laptops:")
for item in laptops:
    print(f"{item}")
print("Cameras:")
for item in cameras:
    print(f"{item}")
# TODO 10: Calculate inventory statistics
# Calculate and display:
# - Total number of products in inventory (store in total_products)
# - Total value of all products (price * quantity for each product) (store in total_value)
# - List of all product names (store in product_names)
# - List of all product prices (store in product_prices)
total_products = len(inventory)
total_value = sum(product[2]*product[3] for product in inventory)
product_names = list(product[1] for product in inventory)
product_prices = list(product[2] for product in inventory)

print("\n\nInventory Statistics:")
print("-" * 60)
# Add your code here
print(f"Total Number of Products in Inventory: {total_products}")
print(f"Total Value of All Products: ${total_value}")
print(f"Product Names: {product_names}")
print(f"Product Prices: {product_prices}")

# TODO 11: Find expensive products using list comprehension
# Use a list comprehension to create a list of products that cost more than $500
# Store in variable: expensive_products
# Display these expensive products
# Hint: expensive_products = [product for product in inventory if product[2] > 500]
expensive_products = [product for product in inventory if product[2] > 500]
print("\n\nExpensive Products (> $500):")
print("-" * 60)
# Add your code here
for product in expensive_products:
    print(product)
# TODO 12: Low stock alert using list comprehension
# Use a list comprehension to create a list of products with quantity less than 5
# Store in variable: low_stock
# Display these low stock products
# Hint: low_stock = [product for product in inventory if product[3] < 5]
low_stock = [product for product in inventory if product[3] < 5]

print("\n\nLow Stock Alert (< 5 units):")
print("-" * 60)
# Add your code here
print(f"{low_stock}")
# TODO 13: Create price list using list comprehension
# Use a list comprehension to create a list of all product prices (store in original_prices)
# Then use another comprehension to apply a 10% discount to all prices (store in discounted_prices)
# Display both the original and discounted price lists
original_prices = list(product[2] for product in inventory)
discounted_prices = list(round(0.9*product[2],2) for product in inventory)

print("\n\nPrice Lists:")
print("-" * 60)
# Add your code here
print(f"Original Prices: {original_prices}")
print(f"Discounted Prices: {discounted_prices}")
# TODO 14: Product name formatting using list comprehension
# Use a list comprehension to create a list of all product names in uppercase (store in uppercase_names)
# Then create another list with product codes (first 3 chars of ID + first 3 chars of name) (store in product_codes)
# Display both lists
uppercase_names = list(product[1].upper() for product in inventory)
product_codes = list(product[0][:3]+product[1][:3] for product in inventory)
print("\n\nFormatted Product Names:")
print("-" * 60)
# Add your code here
print(f"Product Names in Uppercase: {uppercase_names}")
print(f"Product Codes: {product_codes}")
# TODO 15: Using Loops to Process Inventory
# Use a for loop to:
# - Count how many products are in the "Mobile Phones" category (store in mobile_count)
# - Calculate the total value of all "Laptops" in stock (store in laptop_value)
# - Find the most expensive product in the inventory (store in most_expensive)
mobile_count = 0
for product in inventory:
    if product[4] == "Mobile Phones":
        mobile_count += 1
laptop_value = 0
for product in inventory:
    if product[4] == "Laptops":
        laptop_value += product[2] * product[3]
for product in inventory:
    most_expensive = max(inventory, key=lambda product: product[2])
print("\n\nLoop-Based Analysis:")
print("-" * 60)
# Add your code here
print(f"Number of Products in the Mobile Phones category: {mobile_count}")
print(f"Total Values of All Laptops in Stock: {laptop_value}")
print(f"The most expensive product in the inventory: {most_expensive}")
# TODO 16: Using Conditionals with Lists
# Use loops and conditionals to:
# - Create a list of products that need restocking (quantity < 5) (store in restock_list)
# - Create a list of high-value items (price > $500 AND quantity > 10) (store in high_value_items)
# - Count products in different price ranges: under $100, $100-$500, over $500 (store counts in price_ranges dictionary)
restock_list =[]
for product in inventory:
    if product[3] < 5:
        restock_list.append(product)
high_value_items = []
for product in inventory:
    if product[2] > 500 and product[3] > 10:
        high_value_items.append(product)
price_ranges = {}
count1 = 0 # Number of products with price under $100
for product in inventory:
    if product[2] < 100:
        count1 +=1
count2 = 0 # Number of products with price $100-$500
for product in inventory:
    if product[2] >= 100 and product[2] <=500:
        count2 +=1
count3 = 0 # Number of products with price over $500
for product in inventory:
    if product[2] > 500:
        count3 +=1
price_ranges = {
    "under_100": count1,
    "100_to_500" : count2,
    "over_500" : count3
}
    
print("\n\nConditional Analysis:")
print("-" * 60)
# Add your code here
print(f"Products That Need Restocking: {restock_list}")
print(f"High-value Items: {high_value_items}")
print(f"Number of Products in Different Price Ranges: {price_ranges}")

# TODO 17: Define and Use Functions
# Define these functions:
# - calculate_product_value(product): returns price * quantity for a product tuple
# - find_products_by_category(inventory, category): returns list of products in given category
# - apply_discount(inventory, discount_percent): returns new inventory with discounted prices
# Then use these functions to:
# - Calculate total inventory value
# - Find all "Audio" products
# - Create a new inventory with 15% discount applied
def calculate_product_value(prod):
    return prod[2] * prod[3]
def find_products_by_category(inv, category):
    return list(prod for prod in inv if prod[4] == category)
def apply_discount(inv, discount_percent):
    new_inventory = []
    for prod in inv:
        product_id = prod[0]
        product_name = prod[1]
        new_price = round((prod[2])*((100-discount_percent)/100),2)
        quantity = prod[3]
        category = prod[4]
        new_inventory.append((product_id, product_name, new_price, quantity, category))
    return new_inventory
total_inventory_value = sum(calculate_product_value(prod) for prod in inventory)
audio_product = find_products_by_category(inventory, "Audio")
discounted_inventory = apply_discount(inventory, 15)
     
print("\n\nFunction-Based Operations:")
print("-" * 60)
# Add your code here
print(f"Total Inventory Value: {total_inventory_value:.2f}")
print(f"Audio Products: {audio_product}")
print("New Inventory with 15% Discount Applied:")
for product in discounted_inventory:
    print(product)
# TODO 18: Combine Loops, Functions, and List Operations
# Create a function generate_inventory_report(inventory) that:
# - Uses loops to analyze the inventory
# - Returns a dictionary with:
#   - 'total_products': total number of products
#   - 'total_value': sum of all (price * quantity)
#   - 'categories': list of unique categories
#   - 'low_stock': list of products with quantity < 5
#   - 'average_price': average price of all products
# Call the function and display the report
def generate_inventory_report(inv):
    
    total_products = len(inv)
    total_val = sum(prod[2] * prod[3] for prod in inv)
    categories = list(set(prod[4] for prod in inv)) 
    low_stock_list =list(prod for prod in inv if prod[3] < 5)
    average_price = sum(prod[2]*prod[3] for prod in inv)/sum(prod[3] for prod in inv)
    comprehensive_report = {
    "total_products" : total_products,
    "total_value" : round(total_val,2),
    "categories" : categories,
    "low_stock" : low_stock_list,
    "average_price" : round(average_price,2)
    }
    return comprehensive_report
print("\n\nComprehensive Inventory Report:")
print("-" * 60)
# Add your code here
report = generate_inventory_report(inventory)
for key, value in report.items():
    print(f"-'{key}': {value}")