Simport matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [25000, 30000, 22000, 40000, 35000, 50000]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker='o')

plt.title('Monthly Sales Analysis - Line Chart')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)

plt.show()

plt.figure(figsize=(8, 5))
plt.bar(months, sales)

plt.title('Monthly Sales Analysis - Bar Chart')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(axis='y')

plt.show()

# 3. Identify Highest Sales
highest_sales = max(sales)
highest_month = months[sales.index(highest_sales)]

print("Month with Highest Sales:", highest_month)
print("Highest Sales Amount:", highest_sales)