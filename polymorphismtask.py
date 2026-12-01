5654class Employee:
    def calculate_salary(self):
        pass


class PermanentEmployee(Employee):
    def __init__(self, basic_salary, bonus):
        self.basic_salary = basic_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.basic_salary + self.bonus


class ContractEmployee(Employee):
    def __init__(self, working_hours, hourly_rate):
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate


class Intern(Employee):
    def __init__(self, daily_stipend, working_days):
        self.daily_stipend = daily_stipend
        self.working_days = working_days

    def calculate_salary(self):
        return self.daily_stipend * self.working_days


emp1 = PermanentEmployee(30000, 5000)
emp2 = ContractEmployee(100, 200)
emp3 = Intern(500, 20)

print("Permanent Employee Salary:", emp1.calculate_salary())
print("Contract Employee Salary:", emp2.calculate_salary())
print("Intern Salary:", emp3.calculate_salary())
