#1.
class Verify:
    pin= 1234

    def __init__(self):
        pin = int(input("Enter your PIN: "))

        if pin == Verify.pin:
            print("Access granted")
        else:
            print("Access denied")


obj = Verify()



#2.
class Box:

    def get_volume(self):
        volume = self.width * self.height * self.depth
        print("Volume =", volume)


box1 = Box()
box1.width = 5
box1.height = 4
box1.depth = 3

box2 = Box()
box2.width = 10
box2.height = 2
box2.depth = 6

box1.get_volume()
box2.get_volume()


#3.
class Box:

    def __init__(self, width, height, depth):
        self.width = width
        self.height = height
        self.depth = depth

    def get_volume(self):
        volume = self.width * self.height * self.depth
        print("Volume =", volume)


box1 = Box(5, 4, 3)
box2 = Box(10, 2, 6)

box1.get_volume()
box2.get_volume()



#4.
class BillingSystem:

    def __init__(self, country_name, language, customer_id, billing_date, amount_outstanding):
        self.country_name = country_name
        self.language = language
        self.customer_id = customer_id
        self.billing_date = billing_date
        self.amount_outstanding = amount_outstanding

    def display_details(self):
        print("\nCountry:", self.country_name)
        print("Language:", self.language)
        print("Customer ID:", self.customer_id)
        print("Billing Date:", self.billing_date)
        print("Amount Outstanding:", self.amount_outstanding)


c1 = BillingSystem("USA", "English", 101, "07-08-2026", 250.75)
c2 = BillingSystem("Japan", "Japanese", 102, "07-08-2026", 450.50)

c1.display_details()
c2.display_details()


#5.
class Patient:

    hospital_name = "CityCare Hospital"

    def __init__(self, patient_id, name, age, admitted_days, daily_charge):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.admitted_days = admitted_days
        self.daily_charge = daily_charge

    def calculate_bill(self):
        bill = self.admitted_days * self.daily_charge
        print("Bill =", bill)

    @classmethod
    def change_hospital_name(cls, new_name):
        cls.hospital_name = new_name

    @staticmethod
    def is_senior(age):
        if age >= 60:
            print("Senior Citizen")
        else:
            print("Not Senior Citizen")

    def display(self):
        print("Hospital:", Patient.hospital_name)
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Admitted Days:", self.admitted_days)
        print("Daily Charge:", self.daily_charge)


p1 = Patient(101, "Arun", 65, 5, 2500)
p2 = Patient(102, "Priya", 30, 3, 1800)

p1.display()
p1.calculate_bill()
Patient.is_senior(p1.age)

print()

p2.display()
p2.calculate_bill()
Patient.is_senior(p2.age)

Patient.change_hospital_name("Global Hospital")

print("\nNew Hospital Name:", Patient.hospital_name)