class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_number, marks):
        super().__init__(name, age)
        self.roll_number = roll_number
        self.marks = marks

    def display_student(self):
        self.display_person()
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)


obj = Student("Thariq", 21, 101, 92)
obj.display_student()


class Employee:
    def __init__(self, employee_id, employee_name):
        self.employee_id = employee_id
        self.employee_name = employee_name

    def display_employee(self):
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.employee_name)


class Manager(Employee):
    def __init__(self, employee_id, employee_name, department):
        super().__init__(employee_id, employee_name)
        self.department = department

    def display_manager(self):
        self.display_employee()
        print("Department:", self.department)


obj = Manager(1001, "Rahul", "HR")
obj.display_manager()


class Vehicle:
    def start(self):
        print("Vehicle Started")


class Car(Vehicle):
    def drive(self):
        print("Car is Driving")


obj = Car()
obj.start()
obj.drive()

class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def display_account(self):
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)


class SavingsAccount(Account):
    def calculate_interest(self):
        interest = (self.balance * 5) / 100
        interest_amount = self.balance + interest
        print("Interest Amount:", interest_amount)


obj = SavingsAccount(123456, 50000)
obj.display_account()
obj.calculate_interest()


class Member:
    def __init__(self, member_id, member_name):
        self.member_id = member_id
        self.member_name = member_name

    def display_member(self):
        print("Member ID:", self.member_id)
        print("Member Name:", self.member_name)


class LibraryMember(Member):
    def __init__(self, member_id, member_name, books_issued):
        super().__init__(member_id, member_name)
        self.books_issued = books_issued

    def display_library(self):
        self.display_member()
        print("Books Issued:", self.books_issued)


obj = LibraryMember(201, "thariq", 3)
obj.display_library()