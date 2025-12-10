# Homework: Classes
# Read carefully until the end before you start solving the exercises.

# Practice the Basics

# Basic Class

# - Create an empty class HouseForSale
# - Create two instances.
# - Add number_of_rooms and price as instance attributes.
# - Create print statements that show the attribute values for the instances.

class HouseForSale:
    pass
HouseForSale.number_of_rooms = 5
HouseForSale.price = 250000

print(HouseForSale.number_of_rooms)
print(HouseForSale.price)
# ----------------------------------------------------------------------------------------------------------------------

# Instance Methods

# - Create a Computer class.
# - Create method:
#   - turn_on that prints Computer has Turned On
#   - turn_off that prints Computer has Turned Off
# - Create an instance of the Computer class then call each method.

class Computer:
    def turn_on (self):
        print("Computer has turned on")
    def turn_off (self):
        print("Computer has turned off")
pc = Computer()
pc.turn_on()
pc.turn_off()

# ----------------------------------------------------------------------------------------------------------------------

# Constructor with Parameters

# - Create a Dog class.
# - Dog should have a constructor with a name parameter.
# - Dog should have a method say_name that prints the name of the dog.

class Dog:
    def __init__(self, name):
        self.name = name
        print(f"Your dog name is {self.name}")
name=Dog("Rocky")


# ----------------------------------------------------------------------------------------------------------------------

# Inheritance

# Create the classes that would make the following code possible, with the caveat that
# both Dog and Cat must inherit from Animal.

class Animal:
    def __init__(self, name=None):
        self.name = name

    def say_name(self):
        if self.name:
            print(self.name)
        else:
            print("I don't have a name yet.")

    def speak(self):
        print("I can't speak!")


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print("Woof!")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print("Meow!")

animal = Animal()
animal.say_name()   # Prints: I don't have a name yet.
animal.speak()      # Prints: I can't speak!

dog = Dog('Fido')
dog.say_name()      # Prints: Fido
dog.speak()         # Prints: Woof!

cat = Cat('Max')
cat.say_name()      # Prints: Max
cat.speak()         # Prints: Meow!


# ----------------------------------------------------------------------------------------------------------------------

# Exercises
# Exercise 1: Books and Authors

# Create an empty class called Book. Then create three instances.
# Add the following attributes for each of the instances: title, author, and publication_year.
# Create print statements to display the attributes of each one of the instances.

# Pre-code:
class Book:
   pass

book1 = Book()
book1.title = 'To Kill a Mockingbird'
book1.author = 'Harper Lee'
book1.publication_year = 1960

book2 = Book()
book2.title = '1984'
book2.author = 'George Orwell'
book2.publication_year = 1949

book3 = Book()
book3.title = 'The Great Gatsby'
book3.author = 'F. Scott Fitzgerald'
book3.publication_year = 1925

print(f"{book1.title} by {book1.author}, published in {book1.publication_year}")
print(f"{book2.title} by {book2.author}, published in {book2.publication_year}")
print(f"{book3.title} by {book3.author}, published in {book3.publication_year}")

# ----------------------------------------------------------------------------------------------------------------------

# Exercise 2. Vehicle and Types of Vehicles

# Create a Vehicle class.
# - Its constructor should take the name and type of the vehicle and store them as instance attributes.
# - This Vehicle class should also have a show_type() instance method that prints out the
#   message: "<NAME_OF_VEHICLE> is a <TYPE_OF_VEHICLE>"
# - Create Car and Bike classes that inherit from Vehicle.
# - Create instances of Car and Bike and make them show their types.

class Vehicle:
    def __init__(self, name, type):
        self.name = name
        self.type = type
    def show_type(self):
        print(f"{self.name} type is: {self.type}.")

class Car(Vehicle):
    pass
class Bike(Vehicle):
    pass

car1 = Car("Volkswagen", "Car")
bike1 = Bike("Goldwing", "Bike")
car1.show_type()
bike1.show_type()

# ----------------------------------------------------------------------------------------------------------------------

# Exercise 3. Spot and correct the mistakes

# - You are given a task to create a Car class.
# - Each car will have attributes for model and year.
# - Unfortunately, the given code below contains several mistakes.
# - Your task is to find and correct these mistakes to make the code run successfully.
# - Please include a comment in the code explaining the corrections you made and why.

# Pre-code
class Car:
   def __init__(self, model, year): # Added self as the first parameter. The first parameter must always be self which refers to the instance. Assigns attributes correctly using self.attribute = value
       self.model = model # Changed to self.model. This stores the model.
       self.year = year # Changed to self.year. This stores the year.

my_car = Car("Toyota", 2023) # Added the second argument for year as both arguments must be passed.
print(my_car.model)
print(my_car.year)

# ----------------------------------------------------------------------------------------------------------------------

# Exercise 4. SmartHome with Constructor

# Create a SmartHome class that has a constructor __init__ and a send_notification() method.
#
# The constructor should initialize the attributes:
# - home_name
# - location
# - number_of_devices
#
# send_notification() should print a notification including the home_name and location.

# Create instances for the following:
# Home Name      Location      Number of Devices
# Villa Rosa     New York      15 devices
# Green House    California    10 devices
# Sea View       Florida       20 devices

# Call the send_notification() method for each instance, 
# passing a message reminding to turn off the lights.

class SmartHome:
    def __init__(self, home_name, location, number_of_devices):
        self.home_name = home_name
        self.location = location
        self.number_of_devices = number_of_devices

    def send_notification(self, message):
        print(f"Alert: {self.home_name}, {self.location} is sending: {message}")

home1 = SmartHome("Villa Rosa", "New York", 15)
home2 = SmartHome("Green House", "California", 10)
home3 = SmartHome("Sea View", "Florida", 20)

home1.send_notification("Reminder: Please turn off the lights.")
home2.send_notification("Reminder: Please turn off the lights.")
home3.send_notification("Reminder: Please turn off the lights.")

# ----------------------------------------------------------------------------------------------------------------------

# Exercise 5. Inheritance. Spot and correct mistakes

# You should have the following hierarchy of classes:

 # Animal
 # │
 # ├── Mammal
 # │
 # ├── Bird
 # │
 # └── Fish

# Each class has the following attributes:

# - Animal name
# - Mammal name, age, number of legs
# - Bird name, age, can fly or not
# - Fish name, age, number of fins

# But, the provided code for these classes and their instances has several mistakes
# related to hierarchy, class attributes, and instance creation.

# Find and correct these mistakes to make the code work properly.
# Leave a comment in the code explaining what the problems were and why it wouldn't work.
# There are seven mistakes in the pre-code.

# Pre-code
class Animal:
    def __init__(self, name, age):
        self.name = name # The original wrote: name = name. This does NOT assign attributes to the instance.
        self.age = age # The original wrote: age = age. This does NOT assign attributes to the instance.

class Mammal(Animal): # The original class tried to inherit from "Animals" (incorrect name). Changed to Animal to inherit.
    def __init__(self, name, age, num_legs):
        super().__init__(name, age)
        self.num_legs = num_legs

class Bird(Animal):
    def __init__(self, name, age, can_fly): # Bird constructor only had can_fly, missing name & age. Added name and age.
        super().__init__(name, age) #Was missing super(). Added super() to call name and age inheritance.
        self.can_fly = can_fly

class Fish(Animal): # Fish inherited from Mammal (wrong subclass). Changed to inherit from Animal
    def __init__(self, name, age, num_fins):
        super().__init__(name, age) # The original used super().__init__(name, age) in Fish but inherited from Mammal, which expects (name, age, num_legs) missing argument. Now that Fish inherits Animal, this works.
        self.num_fins = num_fins

tiger = Mammal('Tiger', 5, 4)
sparrow = Bird('Sparrow', 1, True) #The Bird instance was created incorrectly only using the can_fly argument and missing the name and age inherited arguments. Corrected this by adding a name and age.
goldfish = Fish('Goldfish', 2, 'Many')

print(tiger.name, tiger.age, tiger.num_legs)
print(sparrow.name, sparrow.age, sparrow.can_fly)
print(goldfish.name, goldfish.age, goldfish.num_fins)
