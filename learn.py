#print statements
#print("i love riding bikes")


#variable is a container for a value (string,integer,boolean,float)
#integers dont need " "

'''
first_name = "bob"
print(first_name)
print(f"hello {first_name}") #f is used for format here and {} is called a place holder
'''

#typecasting : process of converting a variable of one type to another str(),int(),float(),bool()
'''
x = "100"
y = int(x)
print(y+50)
'''

#taking input
'''
name = input("enter name : ")
print("hello", name)
age = int(input("enter age : "))
print("your age is ", age)
'''

#logical operators
'''
age = 23
print(age >= 18 and age <= 60)
'''

#coding practice
'''
Exercise 1: Create variables for your name, age, and college. Print them.
Exercise 2: Take two numbers as input and print their sum, difference, product, and division.
Exercise 3: Take a number as input and print its square and cube.
Exercise 4: Take a number and print its remainder when divided by 5.'''
'''
name = "sidd"
age = "22"
college = "christ university"
print(name,age,college)

num1 = int(input("enter no : "))
num2 = int(input("enter no : "))
print(num1 + num2)
print(num1**2,num1**3)
print(num1%5)
'''

#conditional statements
#if,elif,else
'''
age = 20
if age >= 18:
    print("adult")
elif age >= 13 and age < 18 :
    print("teenager")
else:
    print("kid")
'''

#nested if - if statement inside another if statement
'''
age = 25 
has_id = True

if age >= 18 :
    if has_id :
        print("allowed entry")
    else :
        print("not allowed")
else :
    print("underage")
'''

#for loop
'''
for i in range(5):
    print(i)

num = 3 
for i in range(1,11):
    print(num*i)
'''

#while loop
#for: Generally used when iterating over a sequence or known range.
#while: Generally used when repetition depends on a condition.
'''
i = 1
while i<=5 :
    print(i)
    i = i + 1
'''

#break and continue
'''
for i in range(1,5):
    if i == 3 :
        break
    print(i)

for i in range(1,10) :
    if i == 3 :
        continue
    print(i)
'''

#coding practice
'''
Exercise 1: Take a number and check whether it is positive, negative or zero.

Exercise 2: Take a number and check whether it is even or odd.

Hint: Use % 2.

Exercise 3: Print numbers from 1 to 100 using a for loop.

Exercise 4: Print the multiplication table of a number entered by the user.

Exercise 5: Find the sum of all numbers from 1 to N.(both total & every number also)

Example: N = 5 → Output = 15.

Exercise 6: Print all even numbers between 1 and 50.

Exercise 7: Reverse a number using a while loop.

Example: 1234 → 4321.
'''
'''
num = int(input("enter number = "))
if num == 0 :
    print("zero")
elif num > 0 :
    print("positive")
else :
    print("negative")
'''
'''
num = int(input("enter number = "))
if num % 2 == 0 :
    print("even")
else : 
    print("odd")
'''
'''
for i in range (1,101) :
    print(i)
'''
'''
num = int(input("enter number = "))
for i in range(1,11) :
    print(num*i)
'''
'''
n = int(input("enter number : "))
total = 0 
for i in range(1,n+1):
    total += i
print("sum",total)
'''

'''
for i in range (1,51):
    if i % 2 == 0 :
        print(i)
'''
'''
num = int(input("enter number = "))
reverse = 0
while num > 0 :
    digit = num % 10                  #extracts the last diguit
    reverse = reverse * 10 + digit 
    num = num // 10                   #removes the last digit
print(reverse)
'''
'''
n = int(input("enter number = "))
for i in range (1,n+1) :
    if i % 3 == 0 and i % 5 == 0 :
        print("fizzbuzz")
    elif i % 3 == 0 :
        print("fizz")
    elif i % 5 == 0 :
        print("buzz")
    
    else :
        print(i)
'''


#Important string methods
'''
These are frequently used in coding problems.
text = "hello python"
print(text.upper())       # HELLO PYTHON
print(text.lower())       # hello python
print(text.capitalize())  # Hello python
print(text.title())       # Hello Python
print(text.replace("python", "world"))
print(text.count("l"))    # 2
print(text.find("python")) # 6

More useful methods:
text = " hello "
print(text.strip())  # Removes surrounding spaces
print(text.startswith(" he")) # True
print(text.endswith(" "))     # True
'''

#Important list methods
'''
Learn these properly. You'll use them constantly.
Method	Purpose
append(x)	Adds an element at the end
insert(i, x)	Inserts at an index
remove(x)	Removes a particular value
pop()	Removes and returns last element
pop(i)	Removes element at index i
sort()	Sorts the list
reverse()	Reverses the list
index(x)	Finds the index of a value
count(x)	Counts occurrences
len()	Returns number of elements
'''

#list : it stores multiple values in a single variable, lists are mutable
'''
numbers = [10, 20, 30, 40, 50]
names = ["Ram", "Sam", "John"]
mixed = [10, "Hello", 3.14, True]

1. Accessing list elements
numbers = [10, 20, 30, 40, 50]
print(numbers[0])   # 10
print(numbers[-1])  # 50
print(numbers[1:4]) # [20, 30, 40]


2. Updating list elements
numbers = [10, 20, 30]
numbers[0] = 100
print(numbers)

Output:
[100, 20, 30]


6. Finding the largest and smallest element
numbers = [10, 50, 20, 5, 90]
print(max(numbers))  # 90
print(min(numbers))  # 5
print(sum(numbers))  # 175
print(len(numbers))  # 5
'''
'''
#list activities
numbers = [10, 20, 30, 40, 50]
#accessing - 
print(numbers[0])
#updating
numbers[0]=100
#operations
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(len(numbers))
'''


#coding practice
'''
Strings
1. Take a string and print its reverse.
2. Check whether a string is a palindrome.
Example: madam → Palindrome.
3. Count the number of vowels in a string.
4. Count how many times a particular character appears in a string.
Lists
5. Find the largest element in a list without using max().
6. Find the sum of all elements in a list without using sum().
7. Reverse a list without using reverse().
8. Count how many even and odd numbers exist in a list.
'''
'''
name ="siddhart"
print(name[::-1])      #[::-1] is used for reverse string operation

name = input("enter name = ")
if name == name[::-1] :
    print("yes palindrome")


word = input("enter word = ")
count = 0
for ch in word :        #checks every single chracter in word
    if ch.lower() in "aeiou" :
        count += 1
print(count)


string = input("enter string = ")
target = input("enter target = ")
count = 0
for ch in string :
    if ch == target :
        count += 1
print(count)


list = [10,12,23,45]
largest = list[0]
for num in list :    #checks every single num in list
    if num > largest :
        largest = num
print(largest)

numbers = [10,40,10]
total = 0
for num in numbers :
    total+=num
print(total)

numbers = [1,2,3,4,5,6]
even = 0
odd = 0
for num in numbers :
    if num % 2 == 0 :
        even+=1
    else:
        odd+=1
print(even)
print(odd)

numbers = [10, 50, 20, 90, 30]
largest = float('-inf')
second_largest = float('-inf')
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest:", second_largest)


s = ["h","e","l","l","o"]
left = 0
right = len(s)-1
while left<right:
    s[left],s[right]=s[right],s[left]
    left+=1
    right-=1
print(s)
'''

#tuples : it is similar to lists but here the elements are immutable
# list - [] and tuples - () and set - {}

'''
numbers = (10, 20, 30, 40)

print(numbers[0])  # 10
print(numbers[-1]) # 40
print(len(numbers)) # 4
'''


#set : a collection of unique elements, mutable, doesnt support indexing
'''
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.union(B))
# {1, 2, 3, 4, 5, 6} #gets the unique elements

print(A.intersection(B))
# {3, 4} #gets elements common to both

print(A.difference(B))
# {1, 2} #Elements present in A but not B.

print(A.symmetric_difference(B))
# {1, 2, 5, 6} #Elements present in either set, but not both.
'''



#dictionaries : stores info in key value pairs {}
'''
student = {
    "name": "John",
    "age": 22,
    "city": "Bangalore"
}

print(student["name"])
print(student["age"])

print(student.get("city"))
print(student)

student["age"] = 23                 #adding n updating values
student["college"] = "ABC College"

print(student)

student.pop("city")    #removing
print(student)

for key, value in student.items(): #looping through dictionary
    print(key, value)
'''

#coding practice

#how many times each number occurs
'''
numbers = [1, 2, 2, 3, 3, 3, 4]
frequency = {}
for num in numbers :
    if num in frequency :
        frequency[num]+= 1
    else :
        frequency[num] = 1
print(frequency)
'''

#list comprehensions : shorter way of writing codes 
'''
#normal way -
numbers = []
for i in range(1, 6):
    numbers.append(i)
print(numbers)

#list comprehension way - 
numbers = [i for i in range(1, 6)]
print(numbers)

even = [i for i in range(1, 11) if i % 2 == 0]
print(even)
'''

#coding practice 
'''
Exercise 1 — Tuple
Create a tuple containing 5 numbers. 
Print its first and last elements and count 
how many times a particular number occurs.

Exercise 2 — Set
Given a list, remove all duplicate elements using a set.
Example:
numbers = [1, 2, 2, 3, 4, 4, 5]
Expected: {1, 2, 3, 4, 5}

Exercise 3 — Set operations
Given two sets, find their:
- Union
- Intersection
- Difference
Exercise 4 — Dictionary

Create a student dictionary containing name, age 
and marks. Update the marks and add a college key.

Exercise 5 — Frequency counting
Count the frequency of every element in this list:
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
Expected:
{1: 1, 2: 2, 3: 3, 4: 4}

Exercise 6 — List comprehension
Create a list containing squares of all even 
numbers between 1 and 20 using list comprehension.
'''
'''
numbers = (1,2,3,3,5)
print(numbers[0],numbers[4])
occurs = {}
for num in numbers :
    if num in occurs :
        occurs[num]+=1
    else :
        occurs[num] = 1
print(occurs)

numbers = [1, 2, 2, 3, 4, 4, 5]
answer = set(numbers)    #use set to remove duplicates from a list
print(answer)

student = {
    "name" : "sidd",
    "age" : 23 ,
    "marks" : 100
}
print(student)
student["marks"] = 99
student["college"] = "christ"
print(student)
for key, value in student.items() : #better way of printing
    print (key, value)

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
frequency = {}
for num in numbers :
    if num in frequency :
        frequency[num] += 1
    else :
        frequency[num] = 1
print(frequency)

list = [i*i for i in range(1,20) if i %2 == 0]
print(list)
'''
#leetcode 217 : contains duplicate
'''
nums = [1,2,3,1]
seen = set()
for num in nums :
    if num in seen :
        print("true")
        break
    else :
        seen.add(num)
'''

#Important distinction:
'''
- {1, 2, 3} creates a set.
- {} creates an empty dictionary, NOT an empty set.
- set() creates an empty set.
- () creates an empty tuple.
'''

#functions : reusable block of code performs a particular task
'''
#Imagine you need to add two numbers multiple times. 
# Instead of writing the same logic repeatedly, 
# you create a function once and call it whenever needed.

#normal way - 
a = 10 
b = 10
print(a+b)

#function - 
def sum(a,b) :  #def is the keyword used to define a function
    print(a+b)

sum(10,5)
sum(9,4)

#Parameter: Variable defined in the function.
#Argument: Actual value passed to the function.
'''

#Return vs Print

#Using print():
'''
def add(a, b):    
    print(a + b)
result = add(10, 20)
print(result)

#Output:
#30
#None


#Why None? Because the function printed the result but 
# didn't return anything.

#Using return:
def add(a, b):    
    return a + b
result = add(10, 20)
print(result)
'''

#Output:
#30

'''
Remember:
- print() displays something.
- return gives a value back to the caller.
'''


#types of function arguments - args and kwargs

#scope - determines where a variable can be accessed
'''
#local variable - variable created inside a function
def test():
    x = 10
    print(x)

test()
#global variable - variable created outside a function
x = 100

def test():
    print(x)

test()

x = 10
#Global keyword - Used when you want to modify a global 
# variable inside a function.
def change():
    global x
    x = 20

change()
print(x)
'''
#recursion - it is when a function calls 
# itself to solve a smaller version of the same problem
# recursion calls itself 
#Every recursive function needs:
#1. Base condition: Tells the function when to stop.
#2. Recursive call: Calls the same function with a smaller or simpler input.
'''
def factorial(n):
    if n == 0 or n == 1: # this is the base condition
        return 1

    return n * factorial(n - 1)

print(factorial(5))
'''
'''Base condition (if n == 0 or n == 1:): The stopping rule.
 Once n reaches 1 or 0, it returns 1 directly instead of 
 calling factorial again.

Recursive call (factorial(n - 1)): The function calling itself 
with a smaller input (n - 1) so it moves toward that base condition.
'''

#lambda functions - A lambda is a small anonymous 
# function (a function without a regular function name).

#coding practice - 

#Create a function that accepts two numbers and returns 
# their multiplication.
'''
def product(a,b):
    return a*b
a = int(input("enter number = ")) #mention inputs outside function
b = int(input("enter number = "))
print(product(a,b))
'''
#Create a function that accepts a number and returns "Even" or "Odd".
'''
def check(n):
    if n % 2 == 0 :
        return "even"
    else :
        return "odd"
n = int(input("enter number = "))
print(check(n))
'''
#Write a recursive function to calculate the sum of numbers from 1 to N.
'''
def sum(n):
   if n == 1 : #base condition
      return 1
   return n + sum(n-1) #recursive call
n = int(input("enter number = "))
print(sum(n))
'''
#Write a recursive function to calculate the factorial of a number.
'''
def factorialN(n):
    if n == 0 or n == 1 :
        return 1 
    return n * factorialN(-1)
n = int(input("enter number = "))
print(factorialN(n))
'''

#OOP - programming approach where we organise the code using classes n objects
#class : it is a blueprint used to create objects
#object : actual instance created from a class
'''
class Car:               #car is the class
    brand = "BMW"        #brand and color are the attributes
    color = "Black"

car1 = Car()             #car1 is the object 

print(car1.brand)
print(car1.color)

#multiple objects fomr one class can be created 
#what is the point whne boht the objects will be 
# printing the same value therefore we got constructors

car1 = Car()
car2 = Car()
'''
#constructor : initialises an objects attributes whne it is created
#the __init__() constructor
'''
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("John", 22)
student2 = Student("Sam", 21)

print(student1.name)
print(student2.name)
'''

#methods : Methods are functions defined inside a class. 
# They describe what an object can do.
'''
class Student:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hello, my name is", self.name) #Notice that we call the method using the object:

student1 = Student("John")

student1.introduce()
'''

#Class variable: Shared by all objects of the class unless overridden.
#Instance variable: Belongs to an individual object.

'''
class Student:
    college = "ABC College"  # Class variable

    def __init__(self, name):
        self.name = name    # Instance variable

s1 = Student("John")
s2 = Student("Sam")

print(s1.college)
print(s2.college)

print(s1.name)
print(s2.name)
'''
#main pillars of oops
#1 Inheritance allows one class to acquire properties and methods 
# from another class.
'''
class Animal:              # Parent (base) class
    def eat(self):         # Shared method available to all animals
        print("Eating...")

class Dog(Animal):         # Child class: inherits from Animal
    def bark(self):        # Method specific to Dog
        print("Barking...")

dog = Dog()                # Creates one Dog instance

dog.eat()                  # Found on Animal (inherited) -> "Eating..."
dog.bark()                 # Found directly on Dog        -> "Barking..."
'''

#super() allows a child class to call methods from its parent class.
'''
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

dog = Dog("Tommy", "Labrador")

print(dog.name)
print(dog.breed)
'''

#Polymorphism means one interface, multiple forms.
#Different classes can have methods with the same name but different implementations.
'''
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()
'''

#Another important concept is method overriding.
#A child class can redefine a method inherited from its parent.
'''
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

dog = Dog()
dog.sound()
'''

#Encapsulation means combining data and methods inside a class and controlling access to the data.
#Python uses naming conventions to indicate different levels of access.
'''
class BankAccount:
    def __init__(self):
        self.name = "John"       # Public
        self._balance = 5000     # Protected convention
        self.__pin = 1234        # Name-mangled attribute
'''
'''
- Public: Accessible normally.
- Protected (_): Intended for internal use and subclasses by convention.
- Private (__): Name-mangled by Python, making direct access less straightforward.
'''
'''
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)

print(account.get_balance())
#We access the balance through a method rather than directly 
# exposing the internal attribute.
'''
#Abstraction means hiding implementation details and exposing only the essential functionality.

#ABC creates an abstract base class.
#@abstractmethod defines a method that child classes must implement.
#You cannot directly instantiate an abstract class while it has unimplemented abstract methods.
'''
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark")

dog = Dog()
dog.sound()
'''

#Static method: A function inside a class that doesn't need 
# access to the object or class itself.
'''
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))
'''

#Class method: A method 
# that receives the class itself as its first argument (cls).
'''
class Student:
    college = "ABC College"

    @classmethod
    def change_college(cls, name):
        cls.college = name

Student.change_college("XYZ College")

print(Student.college)
'''

#coding practice - 
'''
Exercise 1 — Create a class

Create a Car class with:
- Brand
- Model
- Year
Create two objects and print their details.
'''
'''
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

car1 = Car("BMW", "M3", 2024)
car2 = Car("Toyota", "Supra", 2023)

print(car1.brand, car1.model, car1.year)
print(car2.brand, car2.model, car2.year)
'''
'''
Exercise 2 — Methods

Create a Calculator class with methods for addition, subtraction, multiplication and division.

'''
'''
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b


calc = Calculator()
print(calc.add(10, 5))       # 15
print(calc.subtract(10, 5))  # 5
print(calc.multiply(10, 5))  # 50
print(calc.divide(10, 5))    # 2.0
'''
'''
Exercise 3 — Inheritance

Create a parent class Employee with name and salary.

Create a child class Developer with an additional programming language attribute.

'''
'''
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language


dev = Developer("Aarav", 90000, "Python")
print(dev.name, dev.salary, dev.language)  # Aarav 90000 Python
'''
'''
Exercise 4 — Polymorphism

Create Dog and Cat classes with a common method called sound(), but different outputs.
'''
'''
class Dog:
    def sound(self):
        return "Woof"
class Cat:
    def sound(self):
        return "Meow"

animals = [Dog(), Cat()]
for animal in animals:
    print(animal.sound())  
'''
'''
Exercise 5 — Encapsulation

Create a BankAccount class with a private balance. Add methods to deposit money, withdraw money and check the balance.
'''
'''
class BankAccount:
    def __init__(self, initial_balance=0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance


acct = BankAccount(500)
acct.deposit(250)
acct.withdraw(100)
print(acct.get_balance())  # 650
'''
'''
Exercise 6 — Abstraction

Create an abstract class Shape with an abstract method area(). Implement it in Rectangle and Circle.
'''
'''
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)


rect = Rectangle(4, 5)
circle = Circle(3)
print(rect.area())          # 20
print(round(circle.area(), 2))  # 28.27
'''

#Exception Handling : try, except, finally, else
'''
try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

else:
    print("You entered:", num)

finally:
    print("Done")
'''

#file handling : File handling allows Python to create, read, write and modify files.

#modules : A module is simply a Python file containing reusable code.
'''
For example, create a file called math_operations.py:

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

Now create another file called main.py:

import math_operations

print(math_operations.add(10, 5))

o/p - 15
'''
#package : A package is a collection of related Python modules organized in a directory.
'''
my_project/
│
├── main.py
│
└── utilities/
    ├── __init__.py
    ├── math_operations.py
    └── string_operations.py
'''

#An iterator is an object that allows us to access elements one at a time.
#They allow us to generate values one at a time instead of storing all values in memory.
#A decorator is a function that modifies or extends the behaviour of another function without changing its original code.

#dsa with python

#time complexity - Time complexity tells us how an algorithm's running time grows as the input size increases.
# big O
#Example 1: O(1) – Constant Time

#numbers = [10, 20, 30, 40, 50]
#print(numbers[0])

#Regardless of whether the list contains 5 or 5 million elements, 
# accessing the first element takes approximately constant time.

'''
Example 2: O(n) - Linear Time
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    print(num)

If there are 5 elements, the loop runs 5 times.
If there are 100 elements, it runs 100 times.
'''
'''
Example 3: O(n²) - Quadratic Time
numbers = [1, 2, 3, 4]

for i in numbers:
    for j in numbers:
        print(i, j)

For 4 elements, the inner operation runs 16 times.
For 100 elements, it runs 10,000 times.
'''
'''
Searching Algorithms - Searching means finding a particular element in a collection.

Linear Search - Check every element until you find the target.

numbers = [10, 20, 30, 40, 50]
target = 30
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index:", i)
        break

Output: Found at index: 2

Time complexity: O(n)
Because in the worst case, we may have to check every element.

Binary Search - Binary search repeatedly divides a sorted list into two halves.
Example:
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50
left = 0
right = len(numbers) - 1
while left <= right:

    mid = (left + right) // 2

    if numbers[mid] == target:
        print("Found at index:", mid)
        break

    elif numbers[mid] < target:
        left = mid + 1

    else:
        right = mid - 1

Output:
Found at index: 4

How does it work?
1. Find the middle element.
2. If it matches the target, stop.
3. If the target is greater, search the right half.
4. If the target is smaller, search the left half.
5. Repeat.

Time complexity: O(log n)

Important: Binary search requires sorted data.

'''
#coding practice - 

#1. Find an element in a list using linear search.
'''
numbers = [10, 20, 30, 40, 50]
target = 30
for i in range(len(numbers)):
    if numbers[i] == target :
        print(i)
        break
else :
    print("not found")
'''

#2. Implement binary search on a sorted list.
'''
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 40

low = 0
high = len(numbers) - 1
found_index = -1

while low <= high:
    mid = (low + high) // 2

    if numbers[mid] == target:
        found_index = mid
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

if found_index != -1:
    print("Found at index:", found_index)
else:
    print("Not found")
'''

#3. Sort a list using bubble sort.
