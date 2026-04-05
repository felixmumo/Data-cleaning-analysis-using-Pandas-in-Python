import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

# Data cleaning
df = df.drop_duplicates()
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Basic analysis
print("Total Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())
print("Max Sale:", df["Sales"].max())

# Sales by category
category_sales = df.groupby("Category")["Sales"].sum()
print("\nSales by Category:")
print(category_sales)

# Best selling product
product_sales = df.groupby("Product")["Sales"].sum()
print("\nBest Product:", product_sales.idxmax())

# Filter high sales
high_sales = df[df["Sales"] > 30000]
print("\nHigh Sales Records:")
print(high_sales)

# Sort data
sorted_data = df.sort_values(by="Sales", ascending=False)
print("\nSorted Data:")
print(sorted_data)
# Visualization (optional, requires matplotlib)
import matplotlib.pyplot as plt
plt.bar(category_sales.index, category_sales.values)
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.title("Total Sales by Category")
plt.show()
#add datalabels to the bar chart
for index, value in enumerate(category_sales.values):
    plt.text(index, value, str(value), ha='center', va='bottom')
plt.bar(category_sales.index, category_sales.values)
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.title("Total Sales by Category")
plt.show()