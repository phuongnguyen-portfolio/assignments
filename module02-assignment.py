#Integrative Assignment: Module 2 - Type Conversion, Expressions, and Business Computations
#Step 1: Define variables
product_name = "Iphone 17" #product name
units_sold_str = "50" #number of units sold as a string
price_per_unit_str = "799.99" #price per unit as a string
tax_rate = 0.07 #7% tax
discount_rate = 0.15 #15% discount
#Step 2: Convert string values to approriate numeric types
units_sold = int(units_sold_str) #Convert units sold to integer
price_per_unit = float(price_per_unit_str) #Convert price per unit to float
#Step 3: Calculate taxed-price
taxed_price = price_per_unit * (1+ tax_rate)
#Step 4: Calculate net_price
net_price = taxed_price * (1- discount_rate)
#Step 5: Calculate total_revenue
total_revenue = net_price * units_sold
#Step 6: Display summary using f-string
print(f"Product: {product_name}") #print product name
print(f"Net Price: ${net_price:.2f}") #print net price rounded to 2 demical places
print(f"Total Revenue: ${total_revenue:.2f}") #print total revenue rounded to 2 demical places