
import numpy as np
print("===== 1. ARRAY PROPERTIES =====")

arr = np.array([10, 20, 30, 40, 50, 60,
                70, 80, 90, 100, 110, 120])

print("Array:", arr)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Dimension:", arr.ndim)
print("Data Type:", arr.dtype)
print("\n===== 2. RESHAPING AN ARRAY =====")

arr = np.arange(1, 25)

print("Original Array:")
print(arr)
arr_2d = arr.reshape(4, 6)

print("\n2D Array (4 Rows, 6 Columns):")
print(arr_2d)
arr_3d = arr.reshape(2, 3, 4)

print("\n3D Array:")
print(arr_3d)
print("\nOriginal Shape:", arr.shape)
print("2D Array Shape:", arr_2d.shape)
print("3D Array Shape:", arr_3d.shape)
print("\n===== 3. ARRAY INDEXING AND SLICING =====")

arr = np.array([10, 20, 30, 40, 50, 60, 70, 80]
print("First Three Elements:", arr[:3])
print("Last Three Elements:", arr[-3:])
print("Elements from Index 2 to 5:", arr[2:6])
print("Even Index Positions:", arr[::2])
print("\n===== 4. MATHEMATICAL OPERATIONS =====")

a = np.array([10, 20, 30, 40, 50])
b = np.array([2, 4, 6, 8, 10])

print("Array A:", a)
print("Array B:", b)

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("\n===== 5. STATISTICAL OPERATIONS =====")

sales = np.array([1200, 1500, 1800, 1100,
                  2000, 2500, 1700])

print("Daily Sales:", sales)

print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Median Sales:", np.median(sales))
print("Standard Deviation:", np.std(sales))
print("\n===== 6. CONDITIONAL FILTERING =====")

marks = np.array([45, 78, 32, 90, 65,
                  28, 85, 55, 95])

print("Student Marks:", marks)
print("Marks Above 60:", marks[marks > 60])
print("Failed Marks:", marks[marks < 40])
print("Count Above 80:", np.sum(marks > 80))
marks[marks < 40] = 40

print("Updated Marks:", marks)
print("\n===== NUMPY ASSIGNMENT COMPLETED =====")
