
import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [100, 150, 120, 180, 200]

plt.plot(months, sales, marker='o')
plt.title("Line Plot")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

plt.bar(months, sales)
plt.title("Bar Plot")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

plt.barh(months, sales)
plt.title("Horizontal Bar Plot")
plt.xlabel("Sales")
plt.ylabel("Months")
plt.show()

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]

plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


products = ['Laptop', 'Mobile', 'Tablet', 'Desktop']
percentage = [40, 30, 20, 10]

plt.pie(percentage, labels=products, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
