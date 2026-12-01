#* Without decorator

# def my_decorator(func):
#     def wrapper():
#         print("Before execution")
#         func()
#         print("After execution")

#     return wrapper()

# def greet():
#     print("Hello")

# obj = my_decorator(greet)

#! "A decorator is a function that takes another function as an argument, adds or modifies its behaviour, and returns a function without modifying the original function's source code."
#* With Decorator

# def my_decorator(func):
#     def wrapper():
#         print("Before Execution")
#         func()
#         print("After Execution")
#     return wrapper

# @my_decorator
# def greet():
#     print("Hello")

# greet()
# @my_decorator is syntactic sugar for greet = my_decorator(greet).

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before Execution")
        result = func(*args, **kwargs)
        print("After Execution")
        return result
    return wrapper

@my_decorator
def greet(name):
    print(f"Hello {name}")

greet("kajal")