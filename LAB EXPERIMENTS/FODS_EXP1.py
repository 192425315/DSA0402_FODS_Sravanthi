import numpy as np

# Student marks
student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 88, 92, 80],
    [88, 95, 85, 90]
])

# Subject names
subjects = ["Math", "Science", "English", "History"]

# Calculate average marks
average = np.mean(student_scores, axis=0)

# Display average marks
print("Average Marks of Each Subject:")

for i in range(len(subjects)):
    print(subjects[i], ":", average[i])

# Find highest average
highest = np.argmax(average)

print("\nSubject with Highest Average:",
      subjects[highest])

print("Highest Average Score:", average[highest])
