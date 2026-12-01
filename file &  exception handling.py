
students = ["Harini", "Priya", "Divya", "Ram", "Kumar"]

try:
    index = int(input("Enter index number: "))
    print("Student Name:", students[index])

except IndexError:
    print("Error: Invalid index number")

except ValueError:
    print("Error: Please enter numbers only")


with open("notes.txt", "w") as file:
    file.write("Python is a programming language.\n")
    file.write("I am learning Python.\n")
    file.write("Python is easy to understand.\n")
    file.write("File handling is useful.\n")
    file.write("Exception handling manages errors.\n")
    
with open("notes.txt", "r") as file:
    data = file.read()
    print("Notes:")
    print(data)

lines = data.splitlines()
print("Total number of lines:", len(lines))

