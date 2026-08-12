class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, roll_number, marks):
        super().__init__(name, age)
        self.roll_number = roll_number
        self.marks = marks


class Result(Student):
    def display(self):
        print("----- Student Details -----")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)


# Main Program
name = input("Enter Name: ")
age = int(input("Enter Age: "))
roll = input("Enter Roll Number: ")
marks = float(input("Enter Marks: "))

r = Result(name, age, roll, marks)
r.display()



# question 2
class Animal:
    def eat(self):
        print("Animal is eating.")


class Dog(Animal):
    def bark(self):
        print("Dog is barking.")


class Puppy(Dog):
    def play(self):
        print("Puppy is playing.")


# Main Program
p = Puppy()

p.eat()
p.bark()
p.play()



# Question 3
class Company:
    def __init__(self, company_name):
        self.company_name = company_name


class Employee(Company):
    def __init__(self, company_name, emp_id, emp_name):
        super().__init__(company_name)
        self.emp_id = emp_id
        self.emp_name = emp_name


class Salary(Employee):
    def __init__(self, company_name, emp_id, emp_name, basic_salary):
        super().__init__(company_name, emp_id, emp_name)
        self.basic_salary = basic_salary

    def display(self):
        print("\n----- Employee Details -----")
        print("Company Name :", self.company_name)
        print("Employee ID  :", self.emp_id)
        print("Employee Name:", self.emp_name)
        print("Salary       :", self.basic_salary)


# Main Program
company = input("Enter Company Name: ")
emp_id = input("Enter Employee ID: ")
emp_name = input("Enter Employee Name: ")
salary = float(input("Enter Salary: "))

e = Salary(company, emp_id, emp_name, salary)
e.display()