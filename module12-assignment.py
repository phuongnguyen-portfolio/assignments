# Module 12 Assignment: Business Analytics Fundamentals and Applications
# GreenGrocer Data Analysis

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Welcome message
print("=" * 60)
print("GREENGROCER BUSINESS ANALYTICS")
print("=" * 60)

# ----- USE THE FOLLOWING CODE TO CREATE SAMPLE DATA (DO NOT MODIFY) -----
# Set seed for reproducibility
np.random.seed(42)

# Store information
stores = ["Tampa", "Orlando", "Miami", "Jacksonville", "Gainesville"]
store_data = {
    "Store": stores,
    "SquareFootage": [15000, 12000, 18000, 10000, 8000],
    "StaffCount": [45, 35, 55, 30, 25],
    "YearsOpen": [5, 3, 7, 2, 1],
    "WeeklyMarketingSpend": [2500, 2000, 3000, 1800, 1500]
}

# Create store dataframe
store_df = pd.DataFrame(store_data)

# Product categories and departments
departments = ["Produce", "Dairy", "Bakery", "Grocery", "Prepared Foods"]
categories = {
    "Produce": ["Organic Vegetables", "Organic Fruits", "Fresh Herbs"],
    "Dairy": ["Milk & Cream", "Cheese", "Yogurt"],
    "Bakery": ["Bread", "Pastries", "Cakes"],
    "Grocery": ["Grains", "Canned Goods", "Snacks"],
    "Prepared Foods": ["Hot Bar", "Salad Bar", "Sandwiches"]
}

# Generate sales data for each store
sales_data = []
dates = pd.date_range(start="2023-01-01", end="2023-12-31", freq="D")

# Base performance factors for each store (relative scale)
store_performance = {
    "Tampa": 1.0, 
    "Orlando": 0.85, 
    "Miami": 1.2, 
    "Jacksonville": 0.75, 
    "Gainesville": 0.65
}

# Base performance factors for each department (relative scale)
dept_performance = {
    "Produce": 1.2,
    "Dairy": 1.0,
    "Bakery": 0.85,
    "Grocery": 0.95,
    "Prepared Foods": 1.1
}

# Generate daily sales data for each store, department, and category
for date in dates:
    # Seasonal factor (higher in summer and December)
    month = date.month
    seasonal_factor = 1.0
    if month in [6, 7, 8]:  # Summer
        seasonal_factor = 1.15
    elif month == 12:  # December
        seasonal_factor = 1.25
    elif month in [1, 2]:  # Winter
        seasonal_factor = 0.9
    
    # Day of week factor (weekends are busier)
    dow_factor = 1.3 if date.dayofweek >= 5 else 1.0  # Weekend vs weekday
    
    for store in stores:
        store_factor = store_performance[store]
        
        for dept in departments:
            dept_factor = dept_performance[dept]
            
            for category in categories[dept]:
                # Base sales amount
                base_sales = np.random.normal(loc=500, scale=100)
                
                # Calculate final sales with all factors and some randomness
                sales_amount = base_sales * store_factor * dept_factor * seasonal_factor * dow_factor
                sales_amount = sales_amount * np.random.normal(loc=1.0, scale=0.1)  # Add noise
                
                # Calculate profit margin (different base margins for departments)
                base_margin = {
                    "Produce": 0.25,
                    "Dairy": 0.22,
                    "Bakery": 0.35,
                    "Grocery": 0.20,
                    "Prepared Foods": 0.40
                }[dept]
                profit_margin = base_margin * np.random.normal(loc=1.0, scale=0.05)
                profit_margin = max(min(profit_margin, 0.5), 0.15)  # Keep within reasonable range
                
                # Calculate profit
                profit = sales_amount * profit_margin
                
                # Add record
                sales_data.append({
                    "Date": date,
                    "Store": store,
                    "Department": dept,
                    "Category": category,
                    "Sales": round(sales_amount, 2),
                    "ProfitMargin": round(profit_margin, 4),
                    "Profit": round(profit, 2)
                })

# Create sales dataframe
sales_df = pd.DataFrame(sales_data)

# Generate customer data
customer_data = []
total_customers = 5000

# Age distribution parameters
age_mean, age_std = 42, 15

# Income distribution parameters (in $1000s)
income_mean, income_std = 85, 30

# Create customer segments (will indirectly influence spending)
segments = ["Health Enthusiast", "Gourmet Cook", "Family Shopper", "Budget Organic", "Occasional Visitor"]
segment_probabilities = [0.25, 0.20, 0.30, 0.15, 0.10]

# Store preference probabilities (matches store performance somewhat)
store_probs = {
    "Tampa": 0.25,
    "Orlando": 0.20,
    "Miami": 0.30,
    "Jacksonville": 0.15,
    "Gainesville": 0.10
}

for i in range(total_customers):
    # Basic demographics
    age = int(np.random.normal(loc=age_mean, scale=age_std))
    age = max(min(age, 85), 18)  # Keep age in reasonable range
    
    gender = np.random.choice(["M", "F"], p=[0.48, 0.52])
    
    income = int(np.random.normal(loc=income_mean, scale=income_std))
    income = max(income, 20)  # Minimum income
    
    # Customer segment
    segment = np.random.choice(segments, p=segment_probabilities)
    
    # Preferred store
    preferred_store = np.random.choice(stores, p=list(store_probs.values()))
    
    # Shopping behavior - influenced by segment
    if segment == "Health Enthusiast":
        visit_frequency = np.random.randint(8, 15)  # Visits per month
        avg_basket = np.random.normal(loc=75, scale=15)
    elif segment == "Gourmet Cook":
        visit_frequency = np.random.randint(4, 10)
        avg_basket = np.random.normal(loc=120, scale=25)
    elif segment == "Family Shopper":
        visit_frequency = np.random.randint(5, 12)
        avg_basket = np.random.normal(loc=150, scale=30)
    elif segment == "Budget Organic":
        visit_frequency = np.random.randint(6, 10)
        avg_basket = np.random.normal(loc=60, scale=10)
    else:  # Occasional Visitor
        visit_frequency = np.random.randint(1, 5)
        avg_basket = np.random.normal(loc=45, scale=15)
    
    # Ensure values are reasonable
    visit_frequency = max(min(visit_frequency, 30), 1)
    avg_basket = max(avg_basket, 15)
    
    # Loyalty tier based on combination of frequency and spending
    monthly_spend = visit_frequency * avg_basket
    if monthly_spend > 1000:
        loyalty_tier = "Platinum"
    elif monthly_spend > 500:
        loyalty_tier = "Gold"
    elif monthly_spend > 200:
        loyalty_tier = "Silver"
    else:
        loyalty_tier = "Bronze"
    
    # Add to customer data
    customer_data.append({
        "CustomerID": f"C{i+1:04d}",
        "Age": age,
        "Gender": gender,
        "Income": income * 1000,  # Convert to actual income
        "Segment": segment,
        "PreferredStore": preferred_store,
        "VisitsPerMonth": visit_frequency,
        "AvgBasketSize": round(avg_basket, 2),
        "MonthlySpend": round(visit_frequency * avg_basket, 2),
        "LoyaltyTier": loyalty_tier
    })

# Create customer dataframe
customer_df = pd.DataFrame(customer_data)

# Create some calculated operational metrics for stores
operational_data = []

for store in stores:
    # Get store details
    store_row = store_df[store_df["Store"] == store].iloc[0]
    square_footage = store_row["SquareFootage"]
    staff_count = store_row["StaffCount"]
    
    # Calculate store metrics
    store_sales = sales_df[sales_df["Store"] == store]["Sales"].sum()
    store_profit = sales_df[sales_df["Store"] == store]["Profit"].sum()
    
    # Calculate derived metrics
    sales_per_sqft = store_sales / square_footage
    profit_per_sqft = store_profit / square_footage
    sales_per_staff = store_sales / staff_count
    inventory_turnover = np.random.uniform(12, 18) * store_performance[store]
    customer_satisfaction = min(5, np.random.normal(loc=4.0, scale=0.3) * 
                                (store_performance[store] ** 0.5))
    
    # Add to operational data
    operational_data.append({
        "Store": store,
        "AnnualSales": round(store_sales, 2),
        "AnnualProfit": round(store_profit, 2),
        "SalesPerSqFt": round(sales_per_sqft, 2),
        "ProfitPerSqFt": round(profit_per_sqft, 2),
        "SalesPerStaff": round(sales_per_staff, 2),
        "InventoryTurnover": round(inventory_turnover, 2),
        "CustomerSatisfaction": round(customer_satisfaction, 2)
    })

# Create operational dataframe
operational_df = pd.DataFrame(operational_data)

# Print data info
print("\nDataframes created successfully. Ready for analysis!")
print(f"Sales data shape: {sales_df.shape}")
print(f"Customer data shape: {customer_df.shape}")
print(f"Store data shape: {store_df.shape}")
print(f"Operational data shape: {operational_df.shape}")

# Print sample of each dataframe
print("\nSales Data Sample:")
print(sales_df.head(3))
print("\nCustomer Data Sample:")
print(customer_df.head(3))
print("\nStore Data Sample:")
print(store_df)
print("\nOperational Data Sample:")
print(operational_df)
# ----- END OF DATA CREATION -----


# TODO 1: Descriptive Analytics - Overview of Current Performance
# 1.1 Calculate and display basic descriptive statistics for sales and profit
# REQUIRED: Store results in variables for testing
def analyze_sales_performance():
    """
    Analyze overall sales performance with descriptive statistics
    REQUIRED: Create and return dictionary with keys:
    - 'total_sales': float
    - 'total_profit': float
    - 'avg_profit_margin': float
    - 'sales_by_store': pandas Series
    - 'sales_by_dept': pandas Series
    """
    # Your code here
    total_sales = float(sales_df['Sales'].sum())
    total_profit = float(sales_df['Profit'].sum())
    avg_profit_margin = float(sales_df['ProfitMargin'].mean())
    sales_by_store = sales_df.groupby('Store')['Sales'].sum()
    sales_by_dept = sales_df.groupby('Department')['Sales'].sum()
    
    sales_performance = {
    'total_sales': total_sales,
    'total_profit': total_profit,
    'avg_profit_margin': avg_profit_margin,
    'sales_by_store': sales_by_store,
    'sales_by_dept': sales_by_dept
    }
    return sales_performance

# 1.2 Create visualizations showing sales distribution by store, department, and time
# REQUIRED: Return matplotlib figures
def visualize_sales_distribution():
    """
    Create visualizations showing how sales are distributed
    REQUIRED: Return tuple of three figures (store_fig, dept_fig, time_fig)
    """
    # Your code here
    sales_by_store = sales_df.groupby('Store')['Sales'].sum().sort_values(ascending=False)
    sales_by_dept = sales_df.groupby('Department')['Sales'].sum().sort_values(ascending=False)
    sales_by_time = sales_df.groupby(sales_df['Date'].dt.to_period('M'))['Sales'].sum().sort_index().to_timestamp()
    # Create the bar chart of sales distribution by store
    store_fig = plt.figure()
    plt.bar(sales_by_store.index, sales_by_store.values)
    plt.title("Sales Distribution by Store")
    plt.xlabel("Store")
    plt.ylabel("Total Sales")
    # Create the horizontal bar chart of sales distribution by department
    dept_fig = plt.figure()
    plt.barh(sales_by_dept.index, sales_by_dept.values)
    plt.title("Sales Distribution by Departmnet")
    plt.xlabel("Department")
    plt.ylabel("Total Sales")
    # Create the line graph of sales distribution by time
    time_fig=plt.figure()
    plt.plot(sales_by_time.index, sales_by_time.values)
    plt.title("Sales Distribution over Time")
    plt.xlabel("Date")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    return store_fig, dept_fig, time_fig
    
# 1.3 Analyze customer segments and their spending patterns
# REQUIRED: Return analysis results
def analyze_customer_segments():
    """
    Analyze customer segments and their relationship to spending
    REQUIRED: Return dictionary with keys:
    - 'segment_counts': pandas Series
    - 'segment_avg_spend': pandas Series
    - 'segment_loyalty': pandas DataFrame
    """
    # Your code here
    segment_counts = customer_df['Segment'].value_counts().sort_values(ascending = False)
    segment_avg_spend = customer_df.groupby('Segment')['MonthlySpend'].mean().sort_values(ascending=False)
    segment_loyalty = pd.crosstab(customer_df['Segment'], customer_df['LoyaltyTier'])
    customer_segments = {
        'segment_counts': segment_counts,
        'segment_avg_spend': segment_avg_spend,
        'segment_loyalty': segment_loyalty
        }
    return customer_segments
# TODO 2: Diagnostic Analytics - Understanding Relationships
# 2.1 Identify factors correlated with sales performance
# REQUIRED: Return correlation results
def analyze_sales_correlations():
    """
    Analyze correlations between various factors and sales performance
    REQUIRED: Return dictionary with keys:
    - 'store_correlations': pandas DataFrame
    - 'top_correlations': list of tuples (factor, correlation)
    - 'correlation_fig': matplotlib figure
    """
    # Your code here
    # Create dataframe 
    df = store_df.merge(operational_df, on = 'Store', how= 'left').set_index('Store')
    factors = ["SalesPerSqFt", "ProfitPerSqFt", "SalesPerStaff", "InventoryTurnover", "CustomerSatisfaction"]
    store_correlations = df[factors + ['AnnualSales']].corr()[['AnnualSales']]


    top_correlations = list(
        store_correlations['AnnualSales']
        .drop('AnnualSales')
        .abs()
        .sort_values(ascending=False)
        .head(3)
        .items()
    )
    # Create matplotlib figure
    correlation_fig = plt.figure(figsize=(8,5))
    plt.scatter(store_correlations.index, store_correlations.values)
    plt.title("Correlation of Store Factors with Annual Sales")
    plt.xlabel("Factor")
    plt.ylabel("Correlation")
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    sales_correlations = {
            'store_correlations': store_correlations,
            'top_correlations': top_correlations,
            'correlation_fig': correlation_fig
            }
    return sales_correlations

# 2.2 Compare stores based on operational metrics
# REQUIRED: Return comparison results
def compare_store_performance():
    """
    Compare stores across different operational metrics
    REQUIRED: Return dictionary with keys:
    - 'efficiency_metrics': pandas DataFrame (with SalesPerSqFt, SalesPerStaff)
    - 'performance_ranking': pandas Series (ranked by profit)
    - 'comparison_fig': matplotlib figure
    """
    # Your code here
    eff = operational_df.set_index('Store')[['SalesPerSqFt', 'SalesPerStaff']].copy()
    performance_ranking = operational_df.set_index('Store')['AnnualProfit'].sort_values(ascending=False)

    comparison_fig = plt.figure(figsize=(8, 4))
    ax = comparison_fig.add_subplot(111)
    eff['SalesPerSqFt'].sort_values().plot(kind='barh', ax=ax)
    ax.set_title('Sales per Sq Ft by Store')
    ax.set_xlabel('Sales per Sq Ft')
    ax.set_ylabel('Store')
    plt.tight_layout()
    
    return {
        'efficiency_metrics': eff,
        'performance_ranking': performance_ranking,
        'comparison_fig': comparison_fig
    }

# 2.3 Analyze seasonal patterns and their impact
# REQUIRED: Return seasonal analysis
def analyze_seasonal_patterns():
    """
    Identify and visualize seasonal patterns in sales data
    REQUIRED: Return dictionary with keys:
    - 'monthly_sales': pandas Series
    - 'dow_sales': pandas Series (day of week)
    - 'seasonal_fig': matplotlib figure
    """
    # Your code here
    sales_df['Date'] = pd.to_datetime(sales_df['Date'])
    sales_df['Month'] = sales_df['Date'].dt.month
    sales_df['DayOfWeek'] = sales_df['Date'].dt.dayofweek  
    sales_df['Season'] = sales_df['Date'].dt.month%12 // 3 + 1  #1 = Winter, 2 = Spring, 3 = Summer, 4 = Fall

    monthly_sales = sales_df.groupby('Month')['Sales'].sum()

    dow_sales = sales_df.groupby('DayOfWeek')['Sales'].sum()

    seasonal_sales = sales_df.groupby('Season')['Sales'].sum()

    plt.figure(figsize=(8,5))
    seasonal_sales.plot(kind='bar')
    plt.title('Sales by Season')
    plt.xlabel('Season (1=Winter, 2=Spring, 3=Summer, 4=Fall)')
    plt.ylabel('Total Sales')
    seasonal_fig = plt.gcf()    
    return {
        'monthly_sales': monthly_sales,
        'dow_sales': dow_sales,
        'seasonal_fig': seasonal_fig
    }    
    

# TODO 3: Predictive Analytics - Basic Forecasting
# 3.1 Create a simple linear regression model to predict store sales
# REQUIRED: Return model results
def predict_store_sales():
    """
    Use linear regression to predict store sales based on store characteristics
    REQUIRED: Return dictionary with keys:
    - 'coefficients': dict (feature: coefficient)
    - 'r_squared': float
    - 'predictions': pandas Series
    - 'model_fig': matplotlib figure
    """
    # Your code here
    x = store_df.merge(operational_df, on='Store').set_index('Store')
    y = x['AnnualSales']
    features = ['SquareFootage', 'StaffCount', 'YearsOpen', 'WeeklyMarketingSpend']
    x_feat = x[features].astype(float)
    
    
    x_mat = np.column_stack([np.ones(len(x_feat)), x_feat.values])
    y_vec = y.values.astype(float)
    
    
    coef, residuals, rank, s = np.linalg.lstsq(x_mat, y_vec, rcond=None)
    intercept = float(coef[0])
    coefs = {features[i]: float(coef[i+1]) for i in range(len(features))}
    coefs_with_intercept = {'intercept': intercept}
    coefs_with_intercept.update(coefs)
    
    
    y_pred = x_mat.dot(coef)
    ss_res = ((y_vec - y_pred) ** 2).sum()
    ss_tot = ((y_vec - y_vec.mean()) ** 2).sum()
    r_squared = float(1 - ss_res / ss_tot) if ss_tot != 0 else 0.0
    predictions = pd.Series(y_pred, index=x_feat.index, name='PredictedAnnualSales')
    
    
    model_fig = plt.figure(figsize=(6, 4))
    ax = model_fig.add_subplot(111)
    ax.scatter(y, predictions)
    lims = [min(y.min(), predictions.min()), max(y.max(), predictions.max())]
    ax.plot(lims, lims, linestyle='--', alpha=0.7)
    ax.set_title('Actual vs Predicted Annual Sales (store-level)')
    ax.set_xlabel('Actual Annual Sales')
    ax.set_ylabel('Predicted Annual Sales')
    plt.tight_layout()
    
    return {
        'coefficients': coefs_with_intercept,
        'r_squared': r_squared,
        'predictions': predictions,
        'model_fig': model_fig
    }

# 3.2 Forecast departmental sales trends
# REQUIRED: Return forecast results
def forecast_department_sales():
    """
    Analyze and forecast departmental sales trends
    REQUIRED: Return dictionary with keys:
    - 'dept_trends': pandas DataFrame
    - 'growth_rates': pandas Series
    - 'forecast_fig': matplotlib figure
    """
    # Your code here
    sales_df['YearMonth'] = sales_df['Date'].dt.to_period('M').dt.to_timestamp()
    dept_monthly = sales_df.groupby(['Department', 'YearMonth'])['Sales'].sum().unstack(level=0).fillna(0)
    dept_monthly = dept_monthly.sort_index()
    
    # Compute simple monthly growth rates (last month vs first month) and linear trend slope
    growth_rates = dept_monthly.apply(lambda col: (col.iloc[-1] - col.iloc[0]) / col.iloc[0] if col.iloc[0] != 0 else np.nan)
    
    # Fit linear regression vs time index for each department to estimate trend and forecast 3 months forward
    forecasts = {}
    months_idx = np.arange(len(dept_monthly.index))
    for dept in dept_monthly.columns:
        y = dept_monthly[dept].values
        slope, intercept, r_val, p_val, se = stats.linregress(months_idx, y)
        # Forecast next 3 months (indices len, len+1, len+2)
        future_idx = np.array([len(months_idx), len(months_idx)+1, len(months_idx)+2])
        future_forecast = intercept + slope * future_idx
        forecasts[dept] = future_forecast
    
    # Build dept_trends: last 12 months + slope
    slopes = {}
    for dept in dept_monthly.columns:
        slope, intercept, r_val, p_val, se = stats.linregress(months_idx, dept_monthly[dept].values)
        slopes[dept] = slope
    dept_trends = pd.DataFrame({
        'MonthlySeries': list(dept_monthly.columns)  # placeholder column to keep shape consistent
    }).drop(columns=['MonthlySeries'])
    # create a DataFrame for slopes and last-month totals
    dept_trends = pd.DataFrame({
        'LastMonthSales': dept_monthly.iloc[-1].astype(float),
        'SlopePerMonth': pd.Series(slopes)
    })
    dept_trends.index.name = 'Department'
    
    # Forecast figure: plot historical monthly totals for top 3 departments by total sales and their forecast points
    top3 = sales_df.groupby('Department')['Sales'].sum().nlargest(3).index.tolist()
    forecast_fig = plt.figure(figsize=(10, 5))
    ax = forecast_fig.add_subplot(111)
    for dept in top3:
        hist = dept_monthly[dept]
        ax.plot(hist.index.to_pydatetime(), hist.values, label=f'{dept} (hist)')
        future_dates = pd.date_range(start=dept_monthly.index[-1] + pd.offsets.MonthBegin(1), periods=3, freq='MS')
        ax.plot(future_dates, forecasts[dept], linestyle='--', marker='o', label=f'{dept} (forecast)')
    ax.set_title('Department Monthly Sales (Top 3) and 3-month Forecast')
    ax.set_xlabel('Month')
    ax.set_ylabel('Sales')
    ax.legend()
    plt.tight_layout()
    
    # Clean up temporary column
    sales_df.drop(columns=['YearMonth'], inplace=True)
    
    return {
        'dept_trends': dept_trends,
        'growth_rates': growth_rates,
        'forecast_fig': forecast_fig
    }


# TODO 4: Integrated Analysis - Business Insights and Recommendations
# 4.1 Identify the most profitable combinations of store, department, and customer segments
# REQUIRED: Return opportunity analysis
def identify_profit_opportunities():
    """
    Identify the most profitable combinations and potential opportunities
    REQUIRED: Return dictionary with keys:
    - 'top_combinations': pandas DataFrame (top 10 store-dept combinations)
    - 'underperforming': pandas DataFrame (bottom 10)
    - 'opportunity_score': pandas Series (by store)
    """
    # Your code here
    comb = sales_df.groupby(['Store', 'Department'])['Profit'].sum().reset_index()
    comb_sorted = comb.sort_values('Profit', ascending=False).reset_index(drop=True)
    top_combinations = comb_sorted.head(10).copy()
    underperforming = comb_sorted.tail(10).copy()
    
    df_ops = operational_df.set_index('Store')[['AnnualProfit', 'CustomerSatisfaction']].copy()
    
    df_norm = (df_ops - df_ops.min()) / (df_ops.max() - df_ops.min())
    opportunity_score = (df_norm['AnnualProfit'] * 0.6 + df_norm['CustomerSatisfaction'] * 0.4).sort_values(ascending=False)
    
    return {
        'top_combinations': top_combinations,
        'underperforming': underperforming,
        'opportunity_score': opportunity_score
    }


# 4.2 Develop recommendations for improving performance
# REQUIRED: Return list of recommendations
def develop_recommendations():
    """
    Develop actionable recommendations based on the analysis
    REQUIRED: Return list of at least 5 recommendation strings
    """
    # Your code here
    recommendations = [
        "Increase marketing spend in Gainesville and Jacksonville with targeted promotions.",
        "Expand Prepared Foods and high-margin Bakery offerings at Miami and Tampa stores.",
        "Introduce a loyalty tier incentive to convert high average spend segments into more frequent visits.",
        "Optimizie staffing in lower-sales-per-staff stores.",
        "Run seasonal promotions centered on summer and December.",
        "Pilot increased inventory turns in Produce and Prepared Foods to reduce spoilage."]
    return recommendations
# TODO 5: Summary Report
# REQUIRED: Generate comprehensive summary
def generate_executive_summary():
    """
    Generate an executive summary of key findings and recommendations
    REQUIRED: Print executive summary with sections:
    - Overview (1 paragraph)
    - Key Findings (3-5 bullet points)
    - Recommendations (3-5 bullet points)
    - Expected Impact (1 paragraph)
    """
    # Your code here
    sales_metrics = analyze_sales_performance()
    total_sales = sales_metrics['total_sales']
    total_profit = sales_metrics['total_profit']
    avg_margin = sales_metrics['avg_profit_margin']
    
   
    top_store = sales_metrics['sales_by_store'].idxmax()
    top_dept = sales_metrics['sales_by_dept'].idxmax()   
    print("\nEXECUTIVE SUMMARY")
    print("-" * 60)
    print("Overview:")
    print("This report demonstrate the overall analysis of GreenGrocer's sales, customers, and operational data from 2023.")
    print(f"GreenGrocer generated approximately ${total_sales:,.0f} in sales and ${total_profit:,.0f} in profit across the five stores in the sample year. "
          f"The weighted average profit margin sits around {avg_margin:.2%}. Sales are highest in {top_store} and {top_dept} is the top performing department.")
    print("The insights from this report provide actionable recommendations to enhance customer engagement, optimize operations, and boost profitablity across five locations in Florida.")
    print("\nKey Findings:")
    print(" - Sales and profitability vary materially by store; Miami and Tampa lead while Gainesville has growth potential.")
    print(" - Prepared Foods and Produce show above-average margins and strong seasonality (summer and December).")
    print(" - Customer segments 'Family Shopper' and 'Gourmet Cook' deliver the highest monthly spend; loyalty tiers track well with spend.")
    print(" - Operational efficiency (sales per sqft and per staff) is a strong predictor of store performance.")
    print("\nRecommendations:")
    print(" - Invest targeted marketing and promotions at underperforming stores with clear ROI tracking (Gainesville, Jacksonville).")
    print(" - Expand high-margin categories (Prepared Foods, Bakery) in high-traffic stores and pilot a premium grab-and-go line.")
    print(" - Strengthen loyalty incentives for high-spend segments and optimize staffing to match weekend peaks.")
    print("\nExpected Impact:")
    print("By reallocating marketing toward high-opportunity stores, optimizing department assortments for seasonality, and improving staffing efficiency, "
          "GreenGrocer can expect higher sales-per-sqft and improved margins across the portfolio within the next year.")
    print("-" * 60)

# Main function to execute all analyses
# REQUIRED: Do not modify function name
def main():
    print("\n" + "=" * 60)
    print("GREENGROCER BUSINESS ANALYTICS RESULTS")
    print("=" * 60)
    
    # Execute analyses in a logical order
    # REQUIRED: Store all results for potential testing
    
    print("\n--- DESCRIPTIVE ANALYTICS: CURRENT PERFORMANCE ---")
    sales_metrics = analyze_sales_performance()
    dist_figs = visualize_sales_distribution()
    customer_analysis = analyze_customer_segments()
    
    print("\n--- DIAGNOSTIC ANALYTICS: UNDERSTANDING RELATIONSHIPS ---")
    correlations = analyze_sales_correlations()
    store_comparison = compare_store_performance()
    seasonality = analyze_seasonal_patterns()
    
    print("\n--- PREDICTIVE ANALYTICS: FORECASTING ---")
    sales_model = predict_store_sales()
    dept_forecast = forecast_department_sales()
    
    print("\n--- BUSINESS INSIGHTS AND RECOMMENDATIONS ---")
    opportunities = identify_profit_opportunities()
    recommendations = develop_recommendations()
    
    print("\n--- EXECUTIVE SUMMARY ---")
    generate_executive_summary()
    
    # Show all figures
    plt.show()
    
    # Return results for testing purposes
    return {
        'sales_metrics': sales_metrics,
        'customer_analysis': customer_analysis,
        'correlations': correlations,
        'store_comparison': store_comparison,
        'seasonality': seasonality,
        'sales_model': sales_model,
        'dept_forecast': dept_forecast,
        'opportunities': opportunities,
        'recommendations': recommendations
    }

# Run the main function
if __name__ == "__main__":
    results = main()