import numpy as np

# Create house dataset
house_data = np.array([
    [3, 1200, 250000],
    [5, 1800, 400000],
    [4, 1500, 300000],
    [6, 2200, 500000],
    [5, 2000, 450000]
])

# Select houses with more than 4 bedrooms
selected_houses = house_data[house_data[:, 0] > 4]

# Calculate average sale price
average_price = np.mean(selected_houses[:, 2])

# Display results
print("Selected Houses:")
print(selected_houses)

print("\nAverage Sale Price:", average_price)
