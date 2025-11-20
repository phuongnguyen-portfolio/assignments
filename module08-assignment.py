# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
# Store in variable: services
# Example: services = {"Web Development": 150, "Data Analysis": 175, ...}
# Include at least 5 different services
services = {"Web Development": 150, "Data Analysis": 175, "Software Development": 160, "Data Visualization": 170, "Machine Learning": 220} 

# TODO 2: Create customer dictionaries
# Each customer should have: company_name, contact_person, email, phone
# Create at least 4 customer dictionaries
# Example: customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", ...}
customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", "email": "johnsmith@gmail.com", "phone": "(555) 808-2020"}
customer2 = {"company_name": "Wild Blue", "contact_person": "Alice Brown", "email": "alicebrown@gmail.com", "phone": "(555) 254-4738"}
customer3 = {"company_name": "Maple Corp", "contact_person": "Bob Davis", "email": "bobdavis@gmail.com", "phone": "(555) 838-2298"}
customer4 = {"company_name": "Summit Networks", "contact_person": "Sarah Lee", "email": "sarahlee@gmail.com", "phone": "(555) 484-3390"}

# TODO 3: Create a master customers dictionary
# Store in variable: customers
# Use customer IDs as keys and customer dictionaries as values
# Example: customers = {"C001": customer1, "C002": customer2, ...}
customers = {"C001": customer1, "C002": customer2, "C003": customer3, "C004": customer4}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
# Add your code here to display all customer information
for id, info in customers.items():
    print(f"- {id}: {info}")
# TODO 5: Look up specific customers
# Use dictionary access to:
# - Get and display customer C002's information (store in c002_info)
# - Get and display customer C003's contact person (store in c003_contact)
# - Try to get customer C999 (doesn't exist) using .get() with a default message (store in c999_info)
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Not Found")
print("\n\nCustomer Lookups:")
print("-" * 60)
# Add your code here
print(f"C002's information: {c002_info}")
print(f"C003's contact person: {c003_contact}")
print(f"C999's information: {c999_info}")
# TODO 6: Update customer information
# - Change customer C001's phone number
# - Add a new field "industry" to customer C002
# - Display the updated customer information
customers["C001"]["phone"] = "(555) 933-4438"
customers["C002"]["industry"] = "Technology"
print("\n\nUpdating Customer Information:")
print("-" * 60)
# Add your code here
for id, info in customers.items():
    print(f"- {id}: {info}")
# TODO 7: Create project dictionaries for each customer
# Each project: {"name": "Project Name", "service": "Service Type", "hours": X, "budget": Y}
# Create a projects dictionary where customer IDs map to lists of projects
# Store in variable: projects
# Example: projects = {"C001": [project1, project2], "C002": [project3], ...}
project1 = {"name": "Web Design", "service": "Web Development", "hours": 40, "budget": 1000, "status": "active"}
project2 = {"name": "Customer Sales Report", "service": "Data Analysis", "hours": 30, "budget": 750, "status": "completed"}
project3 = {"name": "Management App", "service": "Software Development", "hours": 45, "budget": 1500, "status": "completed"}
project4 = {"name": "Marketing Dashboard", "service": "Data Visualization", "hours": 30, "budget": 900, "status": "active"}
project5 = {"name": "Recommendation Engine", "service": "Machine Learning", "hours": 50, "budget": 1750, "status": "pending"}
projects = {"C001": [project1, project2], "C002": [project3], "C003": [project4, project5], "C004": [project5]}

print("\n\nProject Information:")
print("-" * 60)
# Add your code here
for id, proj in projects.items():
    print(f"- {id}: {proj}")
# TODO 8: Calculate project costs
# For each project, calculate: cost = hourly_rate * hours
# Display each project with its calculated cost

# Create a new dictionary that stores all projects
all_projects = {"Project 1": project1, "Project 2": project2, "Project 3": project3, "Project 4": project4, "Project 5": project5}

print("\n\nProject Cost Calculations:")
print("-" * 60)
# Add your code here
for proj, info in all_projects.items():
    service_name = info["service"]
    hourly_rate = services[service_name]
    cost = hourly_rate * info["hours"]
    print(f"{proj} - {info}: {cost}")
# TODO 9: Customer statistics using dictionary methods
# Display:
# - All customer IDs using .keys()
# - All customer companies using .values() and extracting company names
# - Count of total customers using len()

print("\n\nCustomer Statistics:")
print("-" * 60)
# Add your code here
print("All customer IDs:")
for id in customers.keys():
    print(f"{id}")
print("\nAll customer companies:")
for info in customers.values():
    print(f"{info['company_name']}")
print("\nTotal customers:", len(customers))
# TODO 10: Service usage analysis
# Create a dictionary that counts how many projects use each service
# Store in variable: service_counts
# Display the service usage counts
service_counts = {}
for info in projects.values():
    for proj in info:
         service_name = proj["service"]
         service_counts[service_name] = service_counts.get(service_name, 0) + 1
print("\n\nService Usage Analysis:")
print("-" * 60)
# Add your code here
for ser, count in service_counts.items():
    print(f"{ser}: {count}")
# TODO 11: Financial aggregations
# Calculate and display:
# - Total hours across all projects (store in total_hours)
# - Total budget across all projects (store in total_budget)
# - Average project budget (store in avg_budget)
# - Most expensive and least expensive projects (store in max_budget, min_budget)
total_hours = sum(proj["hours"] for info in projects.values() for proj in info)
total_budget = sum(proj["budget"] for info in projects.values() for proj in info)
avg_budget = total_budget / sum(len(info) for info in projects.values())
max_budget = max(proj["budget"] for proj in all_projects.values())
min_budget = min(proj["budget"] for proj in all_projects.values())
print("\n\nFinancial Summary:")
print("-" * 60)
# Add your code here
print(f"Total hours across all projects: {total_hours}")
print(f"Total budget across all projects: ${total_budget}")
print(f"Average project budget: ${avg_budget}")
print(f"Most expensive project: ${max_budget}")
print(f"Least expensive project: ${min_budget}")
# TODO 12: Customer summary report
# For each customer, show:
# - Customer details
# - Number of projects
# - Total hours
# - Total budget

print("\n\nCustomer Summary Report:")
print("-" * 60)
# Add your code here

for id, info in customers.items():
    print(f"Customer ID: {id}")
    print(f"Company name: {info['company_name']}")
    print(f"Contact person: {info['contact_person']}")
    print(f"Email: {info['email']}")
    print(f"Phone number: {info['phone']}")
    # Calculate total number of projects of each customer
    customer_projects = projects.get(id, [])
    number_of_projects = len(customer_projects)
    cus_total_hours = sum(proj["hours"] for proj in customer_projects)
    cus_total_budget = sum(proj["budget"] for proj in customer_projects)
    print(f"Number of projects: {number_of_projects}")
    print(f"Total hours: {cus_total_hours}")
    print(f"Total budget: {cus_total_budget}\n")
# TODO 13: Create rate adjustments using dictionary comprehension
# Create a new dictionary with all service rates increased by 10%
# Store in variable: adjusted_rates
# Use dictionary comprehension: adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}
print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
# Add your code here
print(adjusted_rates)
# TODO 14: Filter customers using dictionary comprehension
# Create a dictionary of only customers who have projects
# Store in variable: active_customers
# Hint: Use the projects dictionary to check which customers have projects
active_customers = {id: info for id, info in customers.items() if projects.get(id)}
print("\n\nActive Customers (with projects):")
print("-" * 60)
# Add your code here
for id, info in active_customers.items():
    print(f"-{id}: {info}")
# TODO 15: Create project summaries using dictionary comprehension
# Create a dictionary mapping customer IDs to their total project budgets
# Store in variable: customer_budgets
# Example result: {"C001": 25000, "C002": 15000, ...}
customer_budgets = {id: sum(proj['budget'] for proj in projects[id]) for id in customers.keys()}
print("\n\nCustomer Budget Totals:")
print("-" * 60)
# Add your code here
print(customer_budgets)
# TODO 16: Service pricing tiers using dictionary comprehension
# Create a dictionary categorizing services as "Premium" (>= 200), "Standard" (100-199), or "Basic" (< 100)
# Store in variable: service_tiers
# Use conditional expressions in the comprehension

print("\n\nService Pricing Tiers:")
print("-" * 60)
# Add your code here
service_tiers = {service_name: ("Premium" if hourly_rate >= 200 else "Standard" if hourly_rate >=100 and hourly_rate <= 199 else "Basic")
                for service_name, hourly_rate in services.items()}
for service, tier in service_tiers.items():                
    print(f"{service}: {tier}")                
# TODO 17: Customer validation function
# Create a function validate_customer(customer_dict) that:
# - Checks if all required fields are present (company_name, contact_person, email, phone)
# - Returns True if valid, False otherwise
# - Use conditional logic to verify each field
# Test it on all customers and report results
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict or not customer_dict[field]:
            return False
    return True
print("\n\nCustomer Validation:")
print("-" * 60)
# Add your code here
for id, info in customers.items():
    print(f"{id}: {validate_customer(info)}")
# TODO 18: Project status tracking with loops and conditionals
# Add a "status" field to each project ("active", "completed", "pending")
# Use a loop to count projects by status
# Store counts in status_counts dictionary
# Display a summary of project statuses
status_counts = {"active": 0, "completed": 0, "pending": 0}
for project in all_projects.values():
    status = project["status"]
    if status in status_counts:
        status_counts[status] += 1
print("\n\nProject Status Summary:")
print("-" * 60)
# Add your code here
for status, count in status_counts.items():
    print(f"{status.capitalize()}: {count}")
# TODO 19: Budget analysis function with aggregation
# Create a function analyze_customer_budgets(projects_dict) that:
# - Takes the projects dictionary as input
# - Uses loops to calculate total and average budget per customer
# - Returns a dictionary with customer IDs as keys and budget stats as values
# - Each value should be a dict with 'total', 'average', and 'count' keys
def analyze_customer_budgets(projects_dict):
    budget_stats = {}
    for id, proj in projects_dict.items():
        if not proj:
            total = 0
            count = 0
            average = 0
        else:
            
            total = sum(p["budget"] for p in proj)
            count = len(proj)
            average = total / count
        budget_stats[id] = {"total": total, "average": average, "count": count}
    return budget_stats
print("\n\nDetailed Budget Analysis:")
print("-" * 60)
# Add your code here
result = analyze_customer_budgets(projects)
for id, info in result.items():
    print(f"-{id}: {info}")
# TODO 20: Service recommendation system
# Create a function recommend_services(customer_id, customers, projects, services) that:
# - Analyzes the customer's past projects
# - Identifies services they haven't used yet
# - Returns a list of recommended services based on their budget range
# - Use loops, conditionals, and dictionary operations
def  recommend_services(customer_id, customers, projects, services):
    past_projects = projects.get(customer_id,[]) #Analyze the customer's past projects
    # Identify used services
    used_services = {proj["service"] for proj in past_projects}
    # Identify services they haven't used yet
    unused_services = {serv for serv in services if serv not in used_services}
    # Calculate customer's budget
    if past_projects:
        average_budget= sum(proj["budget"] for proj in past_projects)/ len(past_projects)
    else: average_budget = 0
    recommendations = {serv for serv in services if services[serv] <= average_budget}
    return recommendations
print("\n\nService Recommendations:")
print("-" * 60)
# Add your code here
all_recommendations = {id: recommend_services(id, customers, projects, services) for id in customers}
for id, rec in all_recommendations.items():
    if rec: 
        print(f"- {id}: {rec}")
    else:
        print(f"- {id}: No suitable services to recommend")