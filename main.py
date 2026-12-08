
print("\nEmployee Management System")

# Parent Class
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print("\n--- EMPLOYEE DETAILS ---")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


# Child Class - Inheritance
class Manager(Employee):
    def __init__(self, emp_id, name, salary, department):
        super().__init__(emp_id, name, salary)
        self.department = department

    # Method Overriding
    def display_details(self):
        super().display_details()
        print("Department:", self.department)


# Get input from user
emp_id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
salary = float(input("Enter Salary: "))

emp_type = input("Is the employee a manager (y/n): ").lower()

if emp_type == 'y':
    department = input("Enter Department: ")
    emp = Manager(emp_id, name, salary, department)
else:
    emp = Employee(emp_id, name, salary)

print("\nEmployee Record Created Successfully!")
emp.display_details()
