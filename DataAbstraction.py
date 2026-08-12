from abc import ABC,abstractmethod

#1
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class rectangle(shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        area=self.length * self.breadth
        print(f"area of this rectangle is {area}")
class circle(shape):
    def __init__(self,radius):
            self.radius=radius
    def area(self):
        area=3.14*self.radius*self.radius
        print(f"area of this circle is {area}")

obj=rectangle(19,2)
obj2=circle(5)
obj.area()
obj2.area()

#2
class vehicle(ABC):
     @abstractmethod
     def start_engine():
          pass

class car(vehicle):
     def start_engine(self):
          print("Car started")
class bike(vehicle):
     def start_engine(self):
          print("bike started")

obj=car()
obj1=bike()
obj.start_engine()
obj1.start_engine()

#3
class BankAccount(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass
class SavingsAccount(BankAccount):
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")
class CurrentAccount(BankAccount):

    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        # Current account allows overdraft up to 1000
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Withdrawal limit exceeded")

obj = SavingsAccount(5000)
obj1 = CurrentAccount(2000)
obj.deposit(1000)
obj.withdraw(3000)
obj1.deposit(500)
obj1.withdraw(3000)
print("Savings Balance:", obj.balance)
print("Current Balance:", obj1.balance)

#4
class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass
class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print("Processing credit card payment")
        print("Amount paid:", amount)
class UPIPayment(Payment):
    def make_payment(self, amount):
        print("Processing UPI payment")
        print("Amount paid:", amount)
class NetBankingPayment(Payment):
    def make_payment(self, amount):
        print("Processing net banking payment")
        print("Amount paid:", amount)

obj = CreditCardPayment()
obj1 = UPIPayment()
obj2 = NetBankingPayment()
obj.make_payment(500)
print()
obj1.make_payment(1000)
print()
obj2.make_payment(2000)

#5
class Notification(ABC):
    @abstractmethod
    def send(self):
        pass
class EmailNotification(Notification):
    def send(self):
        print("Sending notification through Email")
class SMSNotification(Notification):
    def send(self):
        print("Sending notification through SMS")
class PushNotification(Notification):
    def send(self):
        print("Sending notification through Push Notification")

obj1 = EmailNotification()
obj2 = SMSNotification()
obj3 = PushNotification()
obj1.send()
obj2.send()
obj3.send()

#6
class FoodOrder(ABC):
    @abstractmethod
    def place_order():
        pass
    @abstractmethod
    def calculate_bill():
        pass
    
class VegOrder(FoodOrder):
    def __init__(self,price,quantity):
        self.price=price
        self.quantity=quantity
    def place_order(self):
        print("\nVeg Order placed")
    def calculate_bill(self):
        a=self.price*self.quantity
        print(f"the price of {self.quantity} of veg food is {self.price}")
class NonVegOrder(FoodOrder):
    def __init__(self,price,quantity):
        self.price=price
        self.quantity=quantity
    def place_order(self):
        print("\nNon Veg Order placed")
    def calculate_bill(self):
        a=self.price*self.quantity
        print(f"the price of {self.quantity} of non veg food is {self.price}")

obj=VegOrder(500,5)
obj2=NonVegOrder(600,5)
obj.place_order()
obj.calculate_bill()
obj2.place_order()
obj2.calculate_bill()

#7
class LoginSystem(ABC):
    @abstractmethod
    def login(self):
        pass
class AdminLogin(LoginSystem):
    def login(self):
        print("Admin login successful")
class UserLogin(LoginSystem):
    def login(self):
        print("User login successful")

obj = AdminLogin()
obj1 = UserLogin()
obj.login()
obj1.login()