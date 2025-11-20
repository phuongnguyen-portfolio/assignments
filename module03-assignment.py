# Module 3 Assignment: String Manipulation, User Input, and Formatted Output

# Welcome message
print("=" * 50)
print("CUSTOMER ORDER PROCESSING SYSTEM")
print("=" * 50)
print("Please enter the following information:\n")

# Step 1: Collect customer information
customer_name = input("Enter customer name: ").strip().title()
customer_email = input("Enter customer email: ").strip().lower()
# Step 2: Collect order information
product_name = input("Enter product name: ").strip().title()
quantity_str = input("Enter quantity: ").strip()
unit_price_str = input("Enter unit price: ").strip()
# Step 3: Process the information
# Convert quantity to int and unit_price to float
quantity = int(quantity_str)
unit_price = float(unit_price_str)
# Calculate subtotal
subtotal = quantity*unit_price
# Calculte tax amount: 8.5% of subtotal
tax_amount = subtotal*0.085
# Calculate order total
order_total =  subtotal + tax_amount
# Step 4: Display order summary
print("\nORDER SUMMARY")
print("="*13)
print(f"Customer: {customer_name}")
print(f"Email: {customer_email}")
print(f"Product: {product_name}")
print(f"Quantity: {quantity}")
print(f"Unit Price: ${unit_price:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (8.5%): ${tax_amount:.2f}")
print(f"Order Total: ${order_total:.2f}")
