import numpy as np

# Create sales data
sales_data = np.array([
    [100, 150, 200],
    [250, 300, 350],
    [400, 450, 500]
])

# Calculate average price
average_price = np.mean(sales_data)

# Display results
print("Sales Data:")
print(sales_data)

print("\nAverage Price of Products:", average_price)
