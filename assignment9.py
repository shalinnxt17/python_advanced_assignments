from abc import ABC, abstractmethod

# Abstract Base Class
class Person(ABC):

    def __init__(self, id):
        self._id = id

    @abstractmethod
    def get_role_details(self):
        pass

    # Concrete method
    def display_id(self):
        print("Teacher ID:", self._id)


# Child Class
class Teacher(Person):

    def __init__(self, id, subject, department):
        super().__init__(id)
        self.subject = subject
        self.department = department

    def get_role_details(self):
        print("Subject:", self.subject)
        print("Department:", self.department)


# Creating object
teacher = Teacher(101, "Python", "Computer Science")

# Calling methods
teacher.display_id()
teacher.get_role_details()