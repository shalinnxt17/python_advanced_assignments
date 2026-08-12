
class Product:
    def add_stock(self, quantity):
        if quantity > 0:
            self.stock_quantity = self.stock_quantity + quantity
            print("Stock added. New stock:", self.stock_quantity)
        else:
            print("Invalid quantity. Cannot add stock.")

    def sell(self, quantity):
        if quantity <= self.stock_quantity:
            self.stock_quantity = self.stock_quantity - quantity
            print("Sold", quantity, "units. Remaining stock:", self.stock_quantity)
        else:
            print("Not enough stock to sell.")

    def display(self):
        print("Product Name:", self.product_name)
        print("Price:", self.price)
        print("Stock Quantity:", self.stock_quantity)

p1 = Product()
p1.product_name = "Helmet"
p1.price = 1500
p1.stock_quantity = 50
p1.display()


class Employee:
    def calculate_bonus(self):
        self.bonus = self.base_salary * 0.05 * self.years_of_service
        return self.bonus

    def total_salary(self):
        return self.base_salary + self.bonus

    def display(self):
        print("Name:", self.name)
        print("Base Salary:", self.base_salary)
        print("Years of Service:", self.years_of_service)
        print("Bonus:", self.bonus)


e1 = Employee()
e1.name = "Anjali"
e1.base_salary = 30000
e1.years_of_service = 4

e1.calculate_bonus()
e1.display()


class BankAccount:
    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Deposit successful. New Balance:", self.balance)
        else:
            print("Deposit amount must be greater than 0.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawal successful. New Balance:", self.balance)
        else:
            print("Insufficient balance. Withdrawal denied.")

    def display(self):
        print("----- Account Details -----")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
        print("----------------------------")


a1 = BankAccount()
a1.account_holder = "Arjun"
a1.account_number = "SBI1023456"
a1.balance = 5000

a1.display()
a1.deposit(2000)
a1.withdraw(1500)
a1.withdraw(100000)
a1.deposit(-500)

class StudentResult:
    def calculate_result(self):
        self.total = sum(self.marks)
        self.percentage = self.total / len(self.marks)
        print("Total Marks:", self.total)
        print("Percentage:", self.percentage)

    def calculate_grade(self):
        if self.percentage >= 90:
            self.grade = "A"
        elif self.percentage >= 75:
            self.grade = "B"
        elif self.percentage >= 60:
            self.grade = "C"
        else:
            self.grade = "D"
        print("Grade:", self.grade)

    def display(self):
        print("----- Student Result -----")
        print("Student Name:", self.student_name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)
        print("Total:", self.total)
        print("Percentage:", self.percentage)
        print("Grade:", self.grade)
        print("---------------------------")



s1 = StudentResult()
s1.student_name = "Aaron"
s1.roll_number = "ECE2023045"
s1.marks = [92, 88, 95, 90, 85]

s1.calculate_result()
s1.calculate_grade()
s1.display()

class LibraryBook:
    def issue_book(self, quantity):
        available = self.total_copies - self.issued_copies
        if quantity <= available:
            self.issued_copies = self.issued_copies + quantity
            print(quantity, "copies issued. Total issued:", self.issued_copies)
        else:
            print("Not enough copies available to issue.")

    def return_book(self, quantity):
        if quantity <= self.issued_copies:
            self.issued_copies = self.issued_copies - quantity
            print(quantity, "copies returned. Total issued:", self.issued_copies)
        else:
            print("Return quantity exceeds issued copies.")

    def display(self):
        print("----- Library Book Details -----")
        print("Book Title:", self.book_title)
        print("Author:", self.author)
        print("Total Copies:", self.total_copies)
        print("Issued Copies:", self.issued_copies)
        print("Available Copies:", self.total_copies - self.issued_copies)
        print("---------------------------------")



b1 = LibraryBook()
b1.book_title = "Introduction to Algorithms"
b1.author = "Thomas H. Cormen"
b1.total_copies = 10
b1.issued_copies = 3

b1.display()
b1.issue_book(5)
b1.return_book(2)
b1.issue_book(20)    
b1.return_book(100) 
b1.display()

class HotelRoom:
    def book_room(self, rooms):
        available = self.total_rooms - self.booked_rooms
        if rooms <= available:
            self.booked_rooms = self.booked_rooms + rooms
            print(rooms, "room(s) booked. Total booked:", self.booked_rooms)
        else:
            print("Not enough rooms available to book.")

    def cancel_room(self, rooms):
        if rooms <= self.booked_rooms:
            self.booked_rooms = self.booked_rooms - rooms
            print(rooms, "room(s) cancelled. Total booked:", self.booked_rooms)
        else:
            print("Cannot cancel more rooms than booked.")

    def display(self):
        print("----- Hotel Room Details -----")
        print("Room Number:", self.room_number)
        print("Room Type:", self.room_type)
        print("Total Rooms:", self.total_rooms)
        print("Booked Rooms:", self.booked_rooms)
        print("Available Rooms:", self.total_rooms - self.booked_rooms)
        print("-------------------------------")



r1 = HotelRoom()
r1.room_number = "201-210"
r1.room_type = "Deluxe"
r1.total_rooms = 10
r1.booked_rooms = 4

r1.display()
r1.book_room(3)
r1.cancel_room(2)
r1.book_room(15)
r1.cancel_room(50)
r1.display()

class MovieTicket:
    def book_seats(self, seats):
        available = self.total_seats - self.booked_seats
        if seats <= available:
            self.booked_seats = self.booked_seats + seats
            print(seats, "seat(s) booked. Total booked:", self.booked_seats)
        else:
            print("Not enough seats available to book.")

    def cancel_seats(self, seats):
        if seats <= self.booked_seats:
            self.booked_seats = self.booked_seats - seats
            print(seats, "seat(s) cancelled. Total booked:", self.booked_seats)
        else:
            print("Cannot cancel more seats than booked.")

    def display(self):
        print("----- Movie Ticket Details -----")
        print("Movie Name:", self.movie_name)
        print("Total Seats:", self.total_seats)
        print("Booked Seats:", self.booked_seats)
        print("Available Seats:", self.total_seats - self.booked_seats)
        print("---------------------------------")



m1 = MovieTicket()
m1.movie_name = "Interstellar"
m1.total_seats = 100
m1.booked_seats = 40

m1.display()
m1.book_seats(10)
m1.cancel_seats(5)
m1.book_seats(200)    
m1.cancel_seats(500)  
m1.display()

class MobileRecharge:
    def recharge(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Recharge successful. New Balance:", self.balance)
        else:
            print("Recharge amount must be greater than 0.")

    def use_balance(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print(amount, "used. Remaining Balance:", self.balance)
        else:
            print("Insufficient balance.")

    def display(self):
        print("----- Mobile Recharge Details -----")
        print("Mobile Number:", self.mobile_number)
        print("Balance:", self.balance)
        print("------------------------------------")


mob1 = MobileRecharge()
mob1.mobile_number = "9876543210"
mob1.balance = 50

mob1.display()
mob1.recharge(100)
mob1.use_balance(30)
mob1.use_balance(500)
mob1.recharge(-20)
mob1.display()

class Car:
    def refill_fuel(self, litres):
        if litres > 0:
            self.current_fuel = self.current_fuel + litres
            print(litres, "litres refilled. Current Fuel:", self.current_fuel)
        else:
            print("Fuel added must be greater than 0.")

    def drive(self, litres):
        if litres <= self.current_fuel:
            self.current_fuel = self.current_fuel - litres
            print("Drove using", litres, "litres. Remaining Fuel:", self.current_fuel)
        else:
            print("Not enough fuel to drive.")

    def display(self):
        print("----- Car Fuel Details -----")
        print("Car Name:", self.car_name)
        print("Fuel Capacity:", self.fuel_capacity)
        print("Current Fuel:", self.current_fuel)
        print("-----------------------------")



c1 = Car()
c1.car_name = "Hyundai i20"
c1.fuel_capacity = 40
c1.current_fuel = 10

c1.display()
c1.refill_fuel(20)
c1.drive(15)
c1.drive(100)
c1.refill_fuel(-5)
c1.display()

class ShoppingCart:
    def add_item(self, quantity):
        if quantity > 0:
            self.quantity = self.quantity + quantity
            print(quantity, "item(s) added. Total Quantity:", self.quantity)
        else:
            print("Quantity must be greater than 0.")

    def remove_item(self, quantity):
        if quantity > 0:
            if quantity <= self.quantity:
                self.quantity = self.quantity - quantity
                print(quantity, "item(s) removed. Total Quantity:", self.quantity)
            else:
                print("Cannot remove more items than available.")
        else:
            print("Quantity must be greater than 0.")

    def display(self):
        print("----- Shopping Cart Details -----")
        print("Item Name:", self.item_name)
        print("Item Price:", self.item_price)
        print("Quantity:", self.quantity)
        print("Total Price:", self.item_price * self.quantity)
        print("----------------------------------")


cart1 = ShoppingCart()
cart1.item_name = "Notebook"
cart1.item_price = 40
cart1.quantity = 5

cart1.display()
cart1.add_item(3)
cart1.remove_item(2)
cart1.remove_item(100)
cart1.remove_item(-1)
cart1.display()