from abc import ABC, abstractmethod

# Abstract Base Class
class Employee(ABC):

    def __init__(self, basic_salary):
        self._basic_salary = basic_salary

    @abstractmethod
    def calculate_salary(self):
        pass

    # Concrete method
    def display_basic_salary(self):
        print("Basic Salary:", self._basic_salary)


# Child Class
class FullTimeEmployee(Employee):

    def calculate_salary(self):
        hra = self._basic_salary * 0.20
        da = self._basic_salary * 0.10

        total_salary = self._basic_salary + hra + da

        return total_salary


# Creating object
employee = FullTimeEmployee(30000)

# Display basic salary
employee.display_basic_salary()

# Calculate and display total salary
total = employee.calculate_salary()

print("Total Salary:", total)