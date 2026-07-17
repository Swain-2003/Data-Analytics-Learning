
import numpy as np

sales_data = np.genfromtxt(
    "sales_data.csv",
    delimiter=",",
    skip_header=1,
    dtype=str
)

print(sales_data)

import pandas as pd
import numpy as np

# Read the CSV file
df = pd.read_csv("sales_data.csv")


# Basic
# Load the Excel data into a NumPy array.
sales = df.iloc[:,1:].to_numpy()
print(sales)

# # Print the dataset.
print(sales)

# Find the total sales of all products.
total_sales =np.sum(sales)
print(total_sales)
# Find the average sales.
avg_sales =np.mean(sales)
print(avg_sales)

# Find the maximum and minimum sales.
print(np.max(sales))
print(np.min(sales))



# Intermediate
# Find the total sales of each product.
product_total = np.sum(sales,axis=0)
print(product_total)
# Find the total sales of each month.
Total_sales= np.sum(sales,axis=1)
print(Total_sales)

# Find the best-selling product.
product_total= np.sum(sales, axis=0)
best_selling_product=np.argmax(product_total)
print(f"The best-selling product is Product {best_selling_product + 1} with total sales of {product_total[best_selling_product]}.")

# Find the month with the highest sales.
month = np.sum(sales, axis=1)
higest= np.argmax(month)
print(f"The month with the highest sales is Month {higest + 1} with total sales of {month[higest]}.")

# Find the month with the lowest sales.
month = np.sum(sales, axis=1)
lowest= np.argmin(month)
print(f"The month with the lowest sales is Month {lowest + 1} with total sales of {month[lowest]}.")



# Advanced
# Count the number of sales values greater than 250.
count_greater_than_250 = np.sum(sales > 250)
print(f"The number of sales values greater than 250 is: {count_greater_than_250}")
# Increase all sales by 10%.
new_sales =sales * 1.10
print(new_sales)
# Find the average sales of each product.
product_avg = np.mean(sales, axis=0)
print(product_avg)
# Find the average sales of each month.
average_sales = np.mean(sales, axis=1)
print(average_sales)
# Calculate the percentage growth from January to December for each product.
growth=((sales[-1]-sales[0])/sales[0])*100

print(growth)

# Display all sales values greater than the overall average.
avg =np.mean(sales)
greater_than_avg = sales[sales > avg]
print(f"Sales values greater than the overall average ({avg}): {greater_than_avg}")
# Sort the sales values in ascending order.
ascending=np.sort(sales,axis=None)
print(f"Sales values sorted in ascending order: {ascending}")
# Sort the sales values in descending order.
descending = np.sort(sales, axis=None)[::-1]
print(f"Sales values sorted in descending order: {descending}")

# Find the standard deviation of sales.
sales_std=np.std(sales)
print(f"The standard deviation of sales is: {sales_std}")
# Find the variance of sales.
sales_variance=np.var(sales)
print(f"The variance of sales is: {sales_variance}")