# Module 5 Assignment: Loops and Repetition in Business Applications
# QuickMart Sales Analysis

# Welcome message
print("=" * 60)
print("QUICKMART SALES ANALYSIS")
print("=" * 60)

# Monthly sales data per store (in thousands of dollars)
# Data structure: Dictionary with store locations as keys
# Each store contains a list of 12 monthly sales figures (Jan-Dec)
sales_data = {
    "Downtown": [120.5, 115.8, 131.2, 140.5, 150.2, 160.1, 155.3, 148.9, 152.5, 160.8, 165.2, 180.3],
    "Suburb Mall": [85.6, 90.2, 93.5, 100.8, 110.5, 115.7, 120.2, 118.5, 125.6, 130.2, 140.8, 155.5],
    "Westside": [95.2, 88.7, 92.3, 100.5, 105.8, 110.2, 115.7, 120.5, 125.8, 130.2, 135.5, 145.8],
    "University": [55.3, 60.2, 65.8, 70.5, 65.2, 50.1, 45.2, 55.8, 80.5, 85.9, 90.2, 95.3]
}

# Store locations
locations = list(sales_data.keys())

# List of month names for reporting
months = ["January", "February", "March", "April", "May", "June", 
          "July", "August", "September", "October", "November", "December"]

# TODO 1: Calculate the total sales for each month across all stores
# Initialize a list to store the total monthly sales
monthly_totals = []
for month_index in range(12): #Use a for loop with range(12) for months
    total = 0
    for store in locations: #Use a nested for loop to iterate through stores
         total += sales_data[store][month_index]
    monthly_totals.append(total)
    

# TODO 2: Find the month with the highest and lowest total sales
# Initialize variables to track highest and lowest sales
highest_month_index = 0
lowest_month_index = 0
highest_sales = 0
lowest_sales = float('inf')  # Start with infinity for comparison

for month_index in range(len(monthly_totals)):
    month_sales = monthly_totals[month_index]
    if month_sales > highest_sales: #Compare each monthly total against current highest
        highest_sales = month_sales 
        highest_month_index = month_index
    if month_sales < lowest_sales: #Compare each monthly total against current lowest
        lowest_sales = month_sales 
        lowest_month_index = month_index 

        
# TODO 3: Calculate the average monthly sales across all stores
# Your loop code here:
# Store result in: average_monthly_sales (float)
# Hint: Calculate the sum of all monthly totals and divide by the number of months
total_all_months = 0
for total in monthly_totals:
    total_all_months += total
average_monthly_sales = total_all_months/12


# TODO 4: Find the store with the highest annual sales
# Initialize variables to track the best performing store
best_store = ""
best_store_sales = 0
for store in locations: #Use a for loop to iterate through stores
    total_annual_sales = sum(sales_data[store])
    if total_annual_sales > best_store_sales: # Update best_store and best_store_sales variables
        best_store_sales = total_annual_sales
        best_store = store

# TODO 5: Generate a monthly performance report using a while loop
# The report should show each month's total sales and whether it was above or below the monthly average
# Your while loop code here:
# REQUIRED: Use a while loop with a counter variable
# Store performance messages in: performance_report (list)
counter = 0
performance_report = []
while counter < 12:
    month_sales = monthly_totals[counter]
    month = months[counter]
    if month_sales < average_monthly_sales:
        performance = "Below Average"
    else:
        performance = "Above Average"
    report = f"{month}: ${month_sales} ({performance})"
    performance_report.append(report)
    counter += 1

# TODO 6: Bonus challenge - Identify consecutive months with increasing sales
# Your loop code here:
# Store the length of longest streak in: longest_growth_streak (int)
# Store the starting month index in:longest_growth_streak (int)
longest_growth_streak = 0
growth_streak_start = 0
streak = 0
for index in range(11):
    if monthly_totals[index+1] > monthly_totals[index]:
        streak +=1
        if streak > longest_growth_streak:
            longest_growth_streak = streak
            growth_streak_start = index - streak + 1
    else:
        streak = 0
# Print final summary
print("\n" + "=" * 60)
print("QUICKMART SALES ANALYSIS SUMMARY")
print("=" * 60)
# Print your calculated results here
print(f"Best Month: {months[highest_month_index]} - ${highest_sales}")
print(f"Worst Month: {months[lowest_month_index]} - ${lowest_sales}")
print(f"Average Monthly Sales: ${average_monthly_sales:.2f}")
print(f"Best Performing Store: {best_store} - ${best_store_sales:.2f}")
print(f"Longest Growth Streak: {longest_growth_streak} months starting in {months[growth_streak_start]}")