# OOP Exercise 1: Create a Class with instance attributes
# Write a Python program to create a Vehicle class with max_speed and mileage instance attributes.

class Vehicle:
  def __init__(self, max_speed, mileage):
    self.max_speed = max_speed
    self.mileage = mileage

  def __str__(self):
    return(f'{self.max_speed}, {self.mileage}')

Subaru = Vehicle(200, 10000)
print(Subaru)

# OOP Exercise 2: Create a Vehicle class without any variables and methods
class Vehicle2:
  pass

Toyota = Vehicle2()
print(Toyota)

# OOP Exercise 3: Create a child class Bus that will inherit all of the variables
# and methods of the Vehicle class

class Vehicle3:
  def __init__(self, name, max_speed, mileage):
    self.name = name
    self.max_speed = max_speed
    self.mileage = mileage

class Bus(Vehicle3):
  pass

School_bus = Bus("School Volvo", 180, 12)
print("Vehicle name:", School_bus.name, "Speed:", School_bus.max_speed, "Mileage:", School_bus.mileage)

#OOP Exercise 4: Class Inheritance
#Create a Bus class that inherits from the Vehicle class. Give the capacity argument of 
#Bus.seating_capacity() a default value of 50.

class Vehicle4:
  def __init__(self, name, max_speed, mileage):
    self.name = name
    self.max_speed = max_speed
    self.mileage = mileage

  def seating_capacity(self, capacity):
    return f"The seating capacity of a {self.name} is {capacity} passengers"
  
class Bus(Vehicle4):
  def seating_capacity(self, capacity=50):
    return super().seating_capacity(capacity=50)
  
bus4 = Bus("Toyota", 180, 1000)
print(bus4.seating_capacity())

#OOP Exercise 5: Define a property that must have the same value for every class instance (object)
#Define a class attribute”color” with a default value white. I.e., Every Vehicle should be white.

class Vehicle5:
  color = "White"
  def __init__(self, name, max_speed, mileage):
    self.name = name
    self.max_speed = max_speed
    self.mileage = mileage

class Bus(Vehicle5):
  pass

class Car(Vehicle5):
  pass

bus5 = Bus("School Volvo", 180, 12)
car5 = Car("Audi Q5", 240, 18)
print(f'Color: {bus5.color}, Vehicle name: {bus5.name}, Speed: {bus5.max_speed}, Mileage: {bus5.mileage}')
print(car5.color, car5.name)


#OOP Exercise 6: Class Inheritance
#Create a Bus child class that inherits from the Vehicle class. The default fare charge for any vehicle is its seating capacity multiplied by 100 (seating capacity * 100).
#If the vehicle is a Bus instance, we need to add an extra 10% to the full fare as a maintenance charge. Therefore, the total fare for a Bus instance will be the final amount, 
# calculated as total fare plus 10% of the total fare. (final amount = total fare + 10% of the total fare.)
#Note: The bus seating capacity is 50, so the final fare amount should be 5500.
#Use the following code for your parent Vehicle class. We need to access the parent class from within a method of a child class.

class Vehicle6:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus6(Vehicle6):
    def fare(self):
      return super().fare() * 1.1

School_bus = Bus6("School Volvo", 12, 50)
print("Total Bus fare is:", School_bus.fare())

#OOP Exercise 7: Check type of an object
#Write a program to determine which class a given Bus object belongs to.

class Vehicle7:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

class Bus7(Vehicle7):
    pass

School_bus = Bus7("School Volvo", 12, 50)

print(type(School_bus))

# OOP Exercise 8: Determine if School_bus is also an instance of the Vehicle class

class Vehicle8:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

class Bus(Vehicle8):
    pass

School_bus = Bus("School Volvo", 12, 50)

print(isinstance(School_bus, Vehicle8))


# OOP Exercise 9: Check object is a subclass of a particular class
class Animal:
    pass

class Dog(Animal):
    pass

class Puppy(Dog):
    pass

class Cat:
    pass

print(issubclass(Dog, Animal))
print(issubclass(Cat, Animal))
print(issubclass(Animal, Dog))

#OOP Exercise 10: Calculate the area of different shapes using OOP
#You have given a Shape class and subclasses Circle  and Square. The parent class (Shape) has a area() method.
#Now, Write a OOP code to calculate the area of each shapes (each subclass must write its own implementation of area() method to calculates its area).
class Shape:
    def area(self):
        raise NotImplementedError("Area method must be implemented by subclasses")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
      return self.radius ** 2 * 3.14145

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
      return self.side * self.side
# Example of polymorphism
shapes = [Circle(5), Square(7), Circle(3)]

for shape in shapes:
    print(shape.area())  # Output: 78.53975, 49, 28.27431