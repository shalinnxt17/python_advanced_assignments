class Printer:
    def print_document(self):
        print("Printing document...")


class Scanner:
    def scan_document(self):
        print("Scanning document...")


class OfficeMachine(Printer, Scanner):
    pass


obj = OfficeMachine()
obj.print_document()
obj.scan_document()

class OnlinePayment:
    def online_payment(self):
        print("Payment made using Online Payment")


class CashPayment:
    def cash_payment(self):
        print("Payment made using Cash")


class Billing(OnlinePayment, CashPayment):
    pass


obj = Billing()
obj.online_payment()
obj.cash_payment()

class Calling:
    def call(self):
        print("Calling feature enabled")


class Camera:
    def take_photo(self):
        print("Photo captured")


class Smartphone(Calling, Camera):
    pass


obj = Smartphone()
obj.call()
obj.take_photo()

class PersonalInfo:
    def __init__(self):
        self.name = "Rahul"
        self.age = 30


class JobInfo:
    def __init__(self):
        self.employee_id = 101
        self.department = "HR"


class Employee(PersonalInfo, JobInfo):
    def __init__(self):
        PersonalInfo.__init__(self)
        JobInfo.__init__(self)

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)


obj = Employee()
obj.display()

class Logger:
    def log(self):
        print("Log saved successfully")


class Database:
    def connect(self):
        print("Database connected")


class Application(Logger, Database):
    pass


obj = Application()
obj.log()
obj.connect()

class AcademicDetails:
    def __init__(self):
        self.roll_no = 101
        self.marks = 95


class PersonalDetails:
    def __init__(self):
        self.name = "Thariq"
        self.age = 21


class StudentProfile(AcademicDetails, PersonalDetails):
    def __init__(self):
        AcademicDetails.__init__(self)
        PersonalDetails.__init__(self)

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


obj = StudentProfile()
obj.display()


class Engine:
    def engine_info(self):
        print("Engine: 1200 CC Petrol")


class Safety:
    def safety_info(self):
        print("Safety: Airbags and ABS")


class Car(Engine, Safety):
    pass


obj = Car()
obj.engine_info()
obj.safety_info()