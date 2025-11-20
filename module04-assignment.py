# Module 4 Assignment: Conditional Logic in Business Decision-Making
# FastFunds Financial - Loan Approval System

# Welcome message
print("=" * 60)
print("FASTFUNDS FINANCIAL - BUSINESS LOAN EVALUATION SYSTEM")
print("=" * 60)

# In a real system, you would collect this information through input()
# For this assignment, we'll use predefined variables for testing
# IMPORTANT: Do not modify these variable names or types
business_name = "TechSolutions Inc."
years_in_operation = 3.5
annual_revenue = 280000
credit_score = 690
requested_amount = 150000
business_type = "Technology"  # Options: "Retail", "Service", "Manufacturing", "Technology"

# Display the application details
print(f"\nLOAN APPLICATION DETAILS:")
print(f"Business Name: {business_name}")
print(f"Years in Operation: {years_in_operation:.1f} years")
print(f"Annual Revenue: ${annual_revenue:,.2f}")
print(f"Credit Score: {credit_score}")
print(f"Requested Loan Amount: ${requested_amount:,.2f}")
print(f"Business Type: {business_type}")
print("\nPROCESSING APPLICATION...")

# TODO 1: Check if applicant meets basic eligibility requirements
# Implement the rules for basic eligibility using if-else statements
# Store result in: meets_basic_requirements (bool)
# Also store reasons for any failures in: eligibility_reasons (list)
eligibility_reasons = []
meets_basic_requirements = True
if years_in_operation < 2:
    meets_basic_requirements = False
    eligibility_reasons.append("Business must be in operation for at least 2 years")
if annual_revenue < 100000:
    meets_basic_requirements = False
    eligibility_reasons.append("Annual revenue must be at least $100,000")
if credit_score < 600:
    meets_basic_requirements = False
    eligibility_reasons.append("Credit score must be at least 600")
if requested_amount < 25000 or requested_amount > 500000:
    meets_basic_requirements = False
    eligibility_reasons.append("Requested loan amount must be between $25,000 and $500,000")
 


# TODO 2: Determine risk assessment tier (Low, Medium, High, Very High)
# Use nested conditionals or logical operators to implement the risk assessment rules
# Store result in: risk_tier (string)

risk_tier = "Very High"
if meets_basic_requirements:
    if years_in_operation >= 5 and credit_score >=720 and annual_revenue >=300000:
        risk_tier = "Low"
    elif years_in_operation >= 3 and credit_score >=650 and annual_revenue >=150000:
        risk_tier = "Medium"
    else:
        risk_tier = "High"

# TODO 3: Calculate maximum approvable loan amount based on risk tier
# Implement the loan amount approval rules
# Store result in: max_loan_amount (float)
if risk_tier == "Low" or risk_tier == "Medium":
    max_loan_amount = 0.8 * annual_revenue
elif risk_tier == "High":
    max_loan_amount = 0.5 * annual_revenue
else:
    max_loan_amount = 0.25 * annual_revenue


# TODO 4: Apply industry-specific considerations
# Implement additional criteria based on business type
# Store result in: passes_industry_check (bool)
# Store any industry-specific reasons in: industry_reasons (list)
industry_reasons = []
passes_industry_check = True
if business_type == "Retail":
    if requested_amount > 150000 and years_in_operation < 3: 
            passes_industry_check = False
            industry_reasons.append("Retail businesses must have at least 3 years in operation to qualify for more than $150,000")
elif business_type == "Service":
    if requested_amount > 200000 and credit_score < 650:
            passes_industry_check = False
            industry_reasons.append("Service businesses must have a credit score of at least 650 to qualify for more than $200,000")        
elif business_type == "Manufacturing":
    if annual_revenue < 250000:
        passes_industry_check = False
        industry_reasons.append("Manufacturing businesses must have annual revenue of at least $250,000")        
elif business_type == "Technology":
    if years_in_operation < 3 and credit_score < 700:
            passes_industry_check = False
            industry_reasons.append("Technology businesses with less than 3 years in operation must have a credit score of at least 700")        
# TODO 5: Determine applicable interest rate
# Implement interest rate determination rules based on risk tier and business type
# Store result in: interest_rate (float)
if risk_tier == "Low":
    interest_rate = 6.0
elif risk_tier == "Medium":
    interest_rate = 8.0
elif risk_tier == "High":
    interest_rate = 10.5
else:
    interest_rate = 13.0
if business_type == "Technology":
    interest_rate -=0.5
elif business_type == "Manufacturing" and years_in_operation < 3:
    interest_rate +=0.5
    


# TODO 6: Make final decision (Approved, Conditionally Approved, or Denied)
# Combine all the previous assessments to make a final decision
# Store result in: decision (string)
# Store final approved amount in: approved_amount (float)
if not meets_basic_requirements:
    decision = "DENIED"
    approved_amount = 0.0
elif not passes_industry_check:
    decision = "DENIED"
    approved_amount = 0.0
else:
    if requested_amount <= max_loan_amount:
        decision = "APPROVED"
        approved_amount = requested_amount
    else:
        decision = "CONDITIONALLY APPROVED"
        approved_amount = max_loan_amount
recommendations = []
# TODO 7: Generate and display detailed response
# Output the final decision with explanations, including reasons and recommendations
# Use the exact format shown in the Required Output Format section
print("\n=====LOAN DECISION=====")
print(f"Decision: {decision}")
print(f"Risk Assessment: {risk_tier} Risk\n")
print("Loan Details:")
print(f"- Requested Amount: ${requested_amount}")
print(f"- Approved Amount: ${approved_amount}")
print(f"- Interest Rate: {interest_rate}%\n")
print("Reasons:")
print(eligibility_reasons + industry_reasons)
print("\nRecommendations:")
print(recommendations)
