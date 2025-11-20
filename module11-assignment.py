# Module 11 Assignment: Data Visualization with Matplotlib
# SunCoast Retail Visual Analysis

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Welcome message
print("=" * 60)
print("SUNCOAST RETAIL VISUAL ANALYSIS")
print("=" * 60)

# ----- USE THE FOLLOWING CODE TO CREATE SAMPLE DATA (DO NOT MODIFY) -----
# Create a seed for reproducibility
np.random.seed(42)

# Generate dates for 8 quarters (Q1 2022 - Q4 2023)
quarters = pd.date_range(start='2022-01-01', periods=8, freq='Q')
quarter_labels = ['Q1 2022', 'Q2 2022', 'Q3 2022', 'Q4 2022', 
                 'Q1 2023', 'Q2 2023', 'Q3 2023', 'Q4 2023']

# Store locations
locations = ['Tampa', 'Miami', 'Orlando', 'Jacksonville']

# Product categories
categories = ['Electronics', 'Clothing', 'Home Goods', 'Sporting Goods', 'Beauty']

# Generate quarterly sales data for each location and category
quarterly_data = []

for quarter_idx, quarter in enumerate(quarters):
    for location in locations:
        for category in categories:
            # Base sales with seasonal pattern (Q4 higher, Q1 lower)
            base_sales = np.random.normal(loc=100000, scale=20000)
            seasonal_factor = 1.0
            if quarter.quarter == 4:  # Q4 (holiday boost)
                seasonal_factor = 1.3
            elif quarter.quarter == 1:  # Q1 (post-holiday dip)
                seasonal_factor = 0.8
            
            # Location effect
            location_factor = {
                'Tampa': 1.0,
                'Miami': 1.2,
                'Orlando': 0.9,
                'Jacksonville': 0.8
            }[location]
            
            # Category effect
            category_factor = {
                'Electronics': 1.5,
                'Clothing': 1.0,
                'Home Goods': 0.8,
                'Sporting Goods': 0.7,
                'Beauty': 0.9
            }[category]
            
            # Growth trend over time (5% per year, quarterly compounded)
            growth_factor = (1 + 0.05/4) ** quarter_idx
            
            # Calculate sales with some randomness
            sales = base_sales * seasonal_factor * location_factor * category_factor * growth_factor
            sales = sales * np.random.normal(loc=1.0, scale=0.1)  # Add noise
            
            # Advertising spend (correlated with sales but with diminishing returns)
            ad_spend = (sales ** 0.7) * 0.05 * np.random.normal(loc=1.0, scale=0.2)
            
            # Record
            quarterly_data.append({
                'Quarter': quarter,
                'QuarterLabel': quarter_labels[quarter_idx],
                'Location': location,
                'Category': category,
                'Sales': round(sales, 2),
                'AdSpend': round(ad_spend, 2),
                'Year': quarter.year
            })

# Create customer data
customer_data = []
total_customers = 2000

# Age distribution parameters for each location
age_params = {
    'Tampa': (45, 15),      # Older demographic
    'Miami': (35, 12),      # Younger demographic
    'Orlando': (38, 14),    # Mixed demographic
    'Jacksonville': (42, 13)  # Middle-aged demographic
}

for location in locations:
    # Generate ages based on location demographics
    mean_age, std_age = age_params[location]
    customer_count = int(total_customers * {
        'Tampa': 0.3,
        'Miami': 0.35,
        'Orlando': 0.2,
        'Jacksonville': 0.15
    }[location])
    
    ages = np.random.normal(loc=mean_age, scale=std_age, size=customer_count)
    ages = np.clip(ages, 18, 80).astype(int)  # Ensure ages are between 18-80
    
    # Generate purchase amounts
    for age in ages:
        # Younger and older customers spend differently across categories
        if age < 30:
            category_preference = np.random.choice(categories, p=[0.3, 0.3, 0.1, 0.2, 0.1])
        elif age < 50:
            category_preference = np.random.choice(categories, p=[0.25, 0.2, 0.25, 0.15, 0.15])
        else:
            category_preference = np.random.choice(categories, p=[0.15, 0.1, 0.35, 0.1, 0.3])
        
        # Purchase amount based on age and category
        base_amount = np.random.gamma(shape=5, scale=20)
        
        # Product tier (budget, mid-range, premium)
        price_tier = np.random.choice(['Budget', 'Mid-range', 'Premium'], 
                                     p=[0.3, 0.5, 0.2])
        
        tier_factor = {'Budget': 0.7, 'Mid-range': 1.0, 'Premium': 1.8}[price_tier]
        
        purchase_amount = base_amount * tier_factor
        
        customer_data.append({
            'Location': location,
            'Age': age,
            'Category': category_preference,
            'PurchaseAmount': round(purchase_amount, 2),
            'PriceTier': price_tier
        })

# Create DataFrames
sales_df = pd.DataFrame(quarterly_data)
customer_df = pd.DataFrame(customer_data)

# Add some calculated columns
sales_df['Quarter_Num'] = sales_df['Quarter'].dt.quarter
sales_df['SalesPerDollarSpent'] = sales_df['Sales'] / sales_df['AdSpend']

# Print data info
print("\nSales Data Sample:")
print(sales_df.head())
print("\nCustomer Data Sample:")
print(customer_df.head())
print("\nDataFrames created successfully. Ready for visualization!")
# ----- END OF DATA CREATION -----


# TODO 1: Time Series Visualization - Sales Trends
# 1.1 Create a line chart showing overall quarterly sales trends
# REQUIRED: Function must create and return a matplotlib figure
def plot_quarterly_sales_trend():
    """
    Create a line chart showing total sales for each quarter.
    REQUIRED: Return the figure object
    """
    # Your code here
    grouped_quaterly_sales = sales_df.groupby('QuarterLabel')['Sales'].sum()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(grouped_quaterly_sales.index, grouped_quaterly_sales.values, marker = 'o')
    ax.set_title("Quarterly Sales Trends")
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Sales ($)")
    plt.xticks(rotation=45)
    ax.grid(True)
    fig.tight_layout()
    return fig

# 1.2 Create a multi-line chart comparing sales trends across locations
# REQUIRED: Function must create and return a matplotlib figure
def plot_location_sales_comparison():
    """
    Create a multi-line chart comparing quarterly sales across different locations.
    REQUIRED: Return the figure object
    """
    # Your code here
    fig, ax = plt.subplots(figsize=(10, 6))
    locations =['Tampa', 'Miami', 'Orlando', 'Jacksonville']
    colors = ['orange', 'green', 'blue', 'purple']
    markers = ['o', 'x', 's', '^']
    # Create new data frame for each location, calculate the total sales per quarter of the location, reindex to the quarter_labels
    sales_across_locations_df = pd.DataFrame({
        loc: sales_df[sales_df['Location'] == loc].groupby('QuarterLabel')['Sales'].sum().reindex(quarter_labels) for loc in locations}, index = quarter_labels)
    # Loop through locations, colors, markers for each line in the graph
    for loc, col, mar in zip(locations, colors, markers):
        ax.plot(sales_across_locations_df.index, sales_across_locations_df[loc], marker = mar, color = col, label = loc)
        
        
    ax.set_title("Quaterly Sales Trends Across Locations")
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Sales ($)")
    ax.grid(True, linestyle = '--', alpha = 0.5)
    plt.xticks(rotation = 45)
    ax.legend(title = "Location")
    fig.tight_layout()
    return fig

# TODO 2: Categorical Comparison - Product Performance by Location
# 2.1 Create a grouped bar chart comparing category performance by location
# REQUIRED: Function must create and return a matplotlib figure
def plot_category_performance_by_location():
    """
    Create a grouped bar chart showing how each product category performs in different locations.
    REQUIRED: Return the figure object
    """
    # Your code here
    recent_quarter = quarter_labels[-1]
    recent_data = sales_df[sales_df['QuarterLabel'] == recent_quarter]
    # Pivot data:
    pivot_df = recent_data.pivot_table(index='Category', columns = 'Location', values = 'Sales', aggfunc = 'sum')
    
    locations = pivot_df.columns.tolist()
    categories = pivot_df.index.tolist()
    x  = np.arange(len(categories))
    w = 0.15
    colors = ['orange', 'green', 'blue', 'red']
    fig, ax = plt.subplots(figsize=(12, 7))
    for index, loc in enumerate(locations):
        ax.bar(x + index*w, pivot_df[loc], width = w, color = colors[index], edgecolor='black', label = loc)
        
    plt.xticks(x+w*(len(locations)-1)/2, categories, rotation=45)
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales ($)")
    ax.set_title (f"Product Performance by Location of {recent_quarter}")
    ax.legend(title="Location")
    ax.grid(True)
    fig.tight_layout()
    return fig
# 2.2 Create a stacked bar chart showing the composition of sales in each location
# REQUIRED: Function must create and return a matplotlib figure
def plot_sales_composition_by_location():
    """
    Create a stacked bar chart showing the composition of sales across categories for each location.
    REQUIRED: Return the figure object
    """
    # Your code here
    recent_quarter = quarter_labels[-1]
    recent_data = sales_df[sales_df['QuarterLabel'] == recent_quarter]
    pivot_df = recent_data.pivot_table(index='Location', columns = 'Category', values = 'Sales', aggfunc = 'sum')
    pivot_percentage = pivot_df.div(pivot_df.sum(axis=1), axis=0)*100
    locations = pivot_percentage.index.tolist()
    categories = pivot_percentage.columns.tolist()
    x = np.arange(len(locations))
    w = 0.4
    fig,ax = plt.subplots(figsize=(12,10))
    bottom = np.zeros(len(locations))
    colors = ['orange', 'green', 'blue', 'red','yellow']
    for index, category in enumerate(categories):
        ax.bar(x, pivot_percentage[category], width = w, bottom=bottom, color=colors[index], edgecolor = 'black', label= category)
        bottom += pivot_percentage[category].values
        
    plt.xticks(x, locations)
    ax.set_ylabel("Percentage of Total Sales (%)")
    ax.set_xlabel("Location")
    ax.set_title(f"Sales Composition by Product Category of {recent_quarter}")
    ax.legend(title="Category")
    ax.grid(axis='y', linestyle = '--', alpha=0.5)
    fig.tight_layout()
    return fig
                    


# TODO 3: Relationship Analysis - Advertising and Sales
# 3.1 Create a scatter plot to examine the relationship between ad spend and sales
# REQUIRED: Function must create and return a matplotlib figure
def plot_ad_spend_vs_sales():
    """
    Create a scatter plot to visualize the relationship between advertising spend and sales.
    REQUIRED: Return the figure object
    """
    # Your code here
    # Create scatter plot
    fig,ax = plt.subplots(figsize=(8,6))
    ax.scatter(sales_df["AdSpend"], sales_df["Sales"], color = "blue")
    # Optional trendline
    # Find the coefficients array
    array = np.polyfit(sales_df["AdSpend"], sales_df["Sales"],1)
    # Create the trendline function
    trendline_func = np.poly1d(array)
    ax.plot(sales_df["AdSpend"], trendline_func(sales_df["AdSpend"]), color = "red")
    
    ax.set_xlabel("Adertising Spend ($)")
    ax.set_ylabel("Sales ($)")
    ax.set_title("Relationship Between Advertising Spend and Sales")
    ax.legend()
    ax.grid(True)
    fig.tight_layout()
    return fig
    
# 3.2 Create a line chart showing sales per dollar spent on advertising over time
# REQUIRED: Function must create and return a matplotlib figure
def plot_ad_efficiency_over_time():
    """
    Create a line chart showing how efficient advertising spend has been over time.
    REQUIRED: Return the figure object
    """
    # Your code here
    grouped_efficiency = sales_df.groupby("QuarterLabel")["SalesPerDollarSpent"].mean()
    fig,ax = plt.subplots(figsize=(8,5))
    ax.plot(grouped_efficiency.index, grouped_efficiency.values, marker = 'o')
    ax.set_title("Advertising Efficiency Over Time")
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Average Sales per Dollar Spent on Advertising")
    ax.grid(True)
    fig.tight_layout()
    return fig


# TODO 4: Distribution Analysis - Customer Demographics
# 4.1 Create histograms of customer age distribution
# REQUIRED: Function must create and return a matplotlib figure with subplots
def plot_customer_age_distribution():
    """
    Create histograms showing the age distribution of customers, both overall and by location.
    REQUIRED: Return the figure object
    """
    # Your code here
    locations = customer_df['Location'].unique()  
    num_plots = 1 + len(locations)  

    fig, axes = plt.subplots(1, num_plots, figsize=(20,5))

    axes = axes.flatten()

    # Overall 
    age_data = customer_df['Age']
    axes[0].hist(age_data, bins=15, color='teal', edgecolor='black')
    axes[0].axvline(age_data.mean(), color='red', linestyle='--', label=f'Mean: {age_data.mean():.1f}')
    axes[0].axvline(np.median(age_data), color='blue', linestyle='-.', label=f'Median: {np.median(age_data):.1f}')
    axes[0].set_title("Overall Age Distribution")
    axes[0].set_xlabel("Age")
    axes[0].set_ylabel("Frequency")
    axes[0].legend()

    # By location
    for i, loc in enumerate(locations, start=1):
        data_loc = customer_df[customer_df['Location']==loc]['Age']
        axes[i].hist(data_loc, bins=10, color='skyblue', edgecolor='black')
        axes[i].axvline(data_loc.mean(), color='red', linestyle='--', label=f'Mean: {data_loc.mean():.1f}')
        axes[i].axvline(np.median(data_loc), color='blue', linestyle='-.', label=f'Median: {np.median(data_loc):.1f}')
        axes[i].set_title(f"{loc} Age Distribution")
        axes[i].set_xlabel("Age")
        axes[i].set_ylabel("Frequency")
        axes[i].legend()

    fig.tight_layout()
    return fig
# 4.2 Create box plots comparing purchase amounts by age groups
# REQUIRED: Function must create and return a matplotlib figure
def plot_purchase_by_age_group():
    """
    Create box plots showing purchase amounts across different age groups.
    REQUIRED: Return the figure object
    """
    # Your code here
    max_age = customer_df['Age'].max()
    bins = [18, 30, 45, 60, max_age + 1]
    labels = ['18-30', '31-45', '46-60', '61+']
    customer_df['AgeGroup'] = pd.cut(customer_df['Age'], bins=bins, labels=labels, right=True)

    data_to_plot = [customer_df[customer_df['AgeGroup']==grp]['PurchaseAmount'] for grp in labels]

    fig,ax=plt.subplots(figsize=(8,6))
    ax.boxplot(data_to_plot, labels=labels, patch_artist=True,
                boxprops=dict(facecolor='lightblue', color='black'),
                medianprops=dict(color='red'))
    ax.set_title("Purchase Amounts by Age Group")
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Purchase Amount ($)")
    ax.grid(axis='y')
    return fig


# TODO 5: Sales Distribution - Pricing Tiers
# 5.1 Create a histogram of purchase amounts
# REQUIRED: Function must create and return a matplotlib figure
def plot_purchase_amount_distribution():
    """
    Create a histogram showing the distribution of purchase amounts.
    REQUIRED: Return the figure object
    """
    # Your code here
    purchase_amounts = customer_df['PurchaseAmount']
    fig,ax=plt.subplots(figsize=(8,5))
    ax.hist(purchase_amounts, bins = 20, edgecolor='black')
    ax.set_xlabel('Purchase Amount ($)')
    ax.set_ylabel('Number of Purchases')
    ax.grid(True)
    fig.tight_layout()
    return fig
# 5.2 Create a pie chart showing sales breakdown by price tier
# REQUIRED: Function must create and return a matplotlib figure
def plot_sales_by_price_tier():
    """
    Create a pie chart showing the breakdown of sales by price tier.
    REQUIRED: Return the figure object
    """
    # Your code here
    grouped_price_tier = customer_df.groupby('PriceTier')['PurchaseAmount'].sum()
    labels = grouped_price_tier.index.tolist()
    values = grouped_price_tier.values.tolist()
    
    fig,ax=plt.subplots(figsize=(6,6))
    ax.pie(grouped_price_tier, labels = labels, autopct = "%1.1f%%", startangle = 90, colors = ['skyblue', 'lightcoral', 'lightgreen'], wedgeprops={'edgecolor':'black'})
     
    ax.set_title("Sales Breakdown by Price Tier")
    return fig
# TODO 6: Market Share Analysis
# 6.1 Create a pie chart showing sales breakdown by category
# REQUIRED: Function must create and return a matplotlib figure
def plot_category_market_share():
    """
    Create a pie chart showing the market share of each product category.
    REQUIRED: Return the figure object
    """
    # Your code here
    grouped_category = sales_df.groupby('Category')["Sales"].sum()
    labels = grouped_category.index.tolist()
    values = grouped_category.values.tolist()
    
    fig,ax = plt.subplots(figsize=(6,6))
    ax.pie(grouped_category, labels = labels, autopct = "%1.1f%%", startangle = 90, colors = ['skyblue', 'lightcoral', 'lightgreen', 'gold','lightsalmon'], wedgeprops={'edgecolor':'black'})
     
    ax.set_title("Sales Breakdown by Category")
    return fig

# 6.2 Create a pie chart showing sales breakdown by location
# REQUIRED: Function must create and return a matplotlib figure
def plot_location_sales_distribution():
    """
    Create a pie chart showing the distribution of sales across different store locations.
    REQUIRED: Return the figure object
    """
    # Your code here
    grouped_location = sales_df.groupby('Location')["Sales"].sum()
    labels = grouped_location.index.tolist()
    values = grouped_location.values.tolist()
    
    fig,ax=plt.subplots(figsize=(6,6))
    ax.pie(grouped_location, labels = labels, autopct = "%1.1f%%", startangle = 90, colors = ['skyblue', 'lightcoral', 'lightgreen', 'lightsalmon'], wedgeprops={'edgecolor':'black'})
     
    ax.set_title("Sales Breakdown by Location")
    return fig


# TODO 7: Comprehensive Dashboard
# REQUIRED: Function must create and return a matplotlib figure with at least 4 subplots
def create_business_dashboard():
    """
    Create a comprehensive dashboard with multiple subplots highlighting key business insights.
    REQUIRED: Return the figure object with at least 4 subplots
    """
    # Your code here
    fig, axes = plt.subplots(2, 2, figsize=(12,10))
    
    # Subplot 1: Sales Breakdown by Location 
    location_sales = sales_df.groupby('Location')['Sales'].sum()
    axes[0,0].pie(location_sales,
                   labels=location_sales.index,
                   autopct='%1.1f%%',
                   startangle=90,
                   wedgeprops={'edgecolor':'black'})
    axes[0,0].set_title("Sales Breakdown by Location")
    
    # Subplot 2: Bar chart Sales by Category 
    category_sales = sales_df.groupby('Category')['Sales'].sum()
    axes[0,1].bar(category_sales.index, category_sales.values,
                   color='lightsalmon', edgecolor='black')
    axes[0,1].set_title("Sales by Category")
    axes[0,1].set_ylabel("Sales ($)")
    axes[0,1].tick_params(axis='x', rotation=45)
    
    # Subplot 3: Line chart Sales by Quarter 
    quarterly_sales = sales_df.groupby('QuarterLabel')['Sales'].sum()
    axes[1,0].plot(quarterly_sales.index, quarterly_sales.values,
                    marker='o', color='orange')
    axes[1,0].set_title("Trend Sales by Quarter")
    axes[1,0].set_ylabel("Sales")
    axes[1,0].tick_params(axis='x', rotation=45)
    
    # Subplot 4: Histogram AgeGroup
    bins = [18, 25, 35, 45, 55, 65, 80]
    labels = ['18-25','26-35','36-45','46-55','56-65','66-80']
    customer_df['AgeGroup'] = pd.cut(customer_df['Age'], bins=bins, labels=labels, right=True)
    agegroup_counts = customer_df['AgeGroup'].value_counts().sort_index()
    axes[1,1].bar(agegroup_counts.index, agegroup_counts.values,
                   color='green', edgecolor='black')
    axes[1,1].set_title("Customers by AgeGroup")
    axes[1,1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()  # căn chỉnh khoảng cách subplot
    return fig
    
    
    


# Main function to execute all visualizations
# REQUIRED: Do not modify this function name
def main():
    print("\n" + "=" * 60)
    print("SUNCOAST RETAIL VISUAL ANALYSIS RESULTS")
    print("=" * 60)
    
    # REQUIRED: Call all visualization functions and store figures
    # Store each figure in a variable for potential saving/display
    
    # Time Series Analysis
    fig1 = plot_quarterly_sales_trend()
    fig2 = plot_location_sales_comparison()
    
    # Categorical Comparison
    fig3 = plot_category_performance_by_location()
    fig4 = plot_sales_composition_by_location()
    
    # Relationship Analysis
    fig5 = plot_ad_spend_vs_sales()
    fig6 = plot_ad_efficiency_over_time()
    
    # Distribution Analysis
    fig7 = plot_customer_age_distribution()
    fig8 = plot_purchase_by_age_group()
    
    # Sales Distribution
    fig9 = plot_purchase_amount_distribution()
    fig10 = plot_sales_by_price_tier()
    
    # Market Share Analysis
    fig11 = plot_category_market_share()
    fig12 = plot_location_sales_distribution()
    
    # Comprehensive Dashboard
    fig13 = create_business_dashboard()
    
    # REQUIRED: Add business insights summary
    print("\nKEY BUSINESS INSIGHTS:")
    # Your insights here based on the visualizations
    
    # Display all figures
    plt.show()

# Run the main function
if __name__ == "__main__":
    main()