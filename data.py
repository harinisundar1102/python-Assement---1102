import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harini@123",
    database="EmployeeDB"
)

cur = con.cursor()

print("MySQL Connected Successfully!")
employees = []

def add_employee():
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    age = int(input("Enter Employee Age: "))
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))
    phone = input("Enter Phone Number: ")

    employee = {
        "ID": emp_id,
        "Name": name,
        "Age": age,
        "Department": department,
        "Salary": salary,
        "Phone": phone
    }

    employees.append(employee)
    print("Employee Added Successfully!")


def view_employees():
    if not employees:
        print("No Employee Records Found")
    else:
        for employee in employees:
            print("\nEmployee Details:")
            for key, value in employee.items():
                print(key, ":", value)


def update_employee():
    emp_id = int(input("Enter Employee ID to Update: "))

    for employee in employees:
        if employee["ID"] == emp_id:
            employee["Name"] = input("Enter New Name: ")
            employee["Age"] = int(input("Enter New Age: "))
            employee["Department"] = input("Enter New Department: ")
            employee["Salary"] = float(input("Enter New Salary: "))
            employee["Phone"] = input("Enter New Phone Number: ")

            print("Employee Updated Successfully!")
            return

    print("Employee Not Found")


def delete_employee():
    emp_id = int(input("Enter Employee ID to Delete: "))

    for employee in employees:
        if employee["ID"] == emp_id:
            employees.remove(employee)
            print("Employee Deleted Successfully!")
            return

    print("Employee Not Found")

while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        update_employee()

    elif choice == "4":
        delete_employee()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
