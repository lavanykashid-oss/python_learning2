class Parrot :
    name = ""
    age = 0

parrot1 = Parrot() #object
parrot1.name = "Blu"
parrot1.age = 10

parrot2 = Parrot()
parrot2.name = "Kuu"
parrot2.age = 15


print(f"{parrot1.name} is {parrot1.age} years old")
print(f"{parrot2.name} is {parrot2.age} years old")

print("---------------------------------------------------")

class Student:
     
     def __init__(self, name, age):
          self.name = name
          self.age = age
s1 = Student ("Rahul", 20)
print(s1.name)
print(s1.age)

print("------------------ Method in class ------------------")

class student :
     def __init__ (self, name, age):
          self.name = name
          self.age = age
    
     def display(self):
          print("Name :", self.name)
          print("Age :", self.age)

s1 = student("Rohit", 22)
s1.display()


print("------------------------- Inheritance -------------------------")

# Inheritance is a way of creating a new class for using details of an existing class without modifying it.
# The newly formed class is a derived class (or child class). 
# Similarly, the existing class is a base class (or parent class).

class Animal :
     
     def eat (self):
        print("I can eat!")
        
     def sleep (self):
        print("I can Sleep")

#derived class
class Dog(Animal):

    def bark(Animal):
         print("i Can Bark Woof woof!!")

#object
dog1 = Dog()

#calling base class member 
dog1.eat()
dog1.sleep()

#calling member of derived class
dog1.bark()


print("--------------------- Encapsulation ----------------------")

class Computer :
    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling Price: {}" .format(self.__maxprice))

    def setMax(self, price):
        self.__maxprice = price

c = Computer ()
c.sell()

c.__maxprice = 1000
c.sell()

c.setMax(1000)
c.sell()

#private variable
# cant access directly private variable gives you error (__)
# class Student:

#     def __init__(self):
#         self.__marks = 90


# s = Student()
# print(s.__marks)

#accessing private variable

class Student:

    def __init__ (self):
        self.__marks = 90
    
    def get_marks(self):
        return self.__marks
    
s = Student()
print(s.get_marks())


print("------------------------------ Polymorphism ------------------------")

# Polymorphism means "many forms".
# The same method name behaves differently for different objects.

class Dog :
    def sound(self):
        print("Bark")

class Cat:
     def sound(self):
         print("Meow")

d = Dog()
c = Cat()

d.sound()
c.sound()

print("----------------------- Method Overrinding ------------------")
#method overriding 

class Animal:
    def sound(self):
        print("Animal Sound")

class Dog(Animal):
     def sound(self):
         print("Bark")

d = Dog()

d.sound()

class Person:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


class Student(Person):

    def __init__(self, name, roll):
        super().__init__(name)
        self.__roll = roll

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.__roll)


s1 = Student("Rahul", 101)

s1.display()