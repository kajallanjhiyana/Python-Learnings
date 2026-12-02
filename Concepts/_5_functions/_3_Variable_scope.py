# Variable scope means where a variable can be accessed in your Python program.

#* Local variables
#! A variable created inside a function is called a local variable.
def student():
    name = "Kajal"
    age = 22

    print(name)
    print(age)

student()

#* Global variables
#! A variable created outside all functions, at the module level, is called a global variable.

college = "ABC College"

def student():
    college = "def college"
    print(college) #def college

student()
print(college) #ABC College

#! Reading a global variable inside a function is allowed.
#! Assigning to a variable inside a function normally makes it local, unless declared otherwise.

#* global keyword

college = "ABC College"

def student():
    global college
    college = "def college"
    print(college) #def college

student()
print(college) #def college

#! Avoid using global frequently in real projects. It can make code difficult to test, maintain and debug. Prefer returning values or using class instances when appropriate.

#* nonlocal keyword
#! nonlocal is used inside a nested function to modify a variable belonging to its nearest enclosing function.
def outer():
    message = "Hello"

    def inner():
        print(message)

    inner()

outer()

# outer() is the outer function.
# inner() is the nested function.
# message belongs to outer().
# inner() can access it.

#* Variable scope (LEGB rule)
# L – Local
# Inside the current function.
name = "Global"

def outer():

    name = "Enclosing"

    def inner():

        name = "Local"

        print(name)

    inner()

outer() #Local
# Python finds name in the local scope first, so it doesn't need to search the other scopes.

# E – Enclosing
# Inside the nearest outer function.

name = "Global"

def outer():

    name = "Enclosing"

    def inner():

        print(name)

    inner()

outer() #Enclosing
# Python couldn't find name locally, so it searched the enclosing scope.

# G – Global
# At the module level.
name = "Global"

def outer():

    def inner():

        print(name)

    inner()

outer() #Global
# Python searches the global scope next.

# B – Built-in
# Python's built-in names, such as print(), len(), sum().
def example():
    print(len("Python"))

example() #6
#Python finds len in the built-in scope.

