# It is a special type of iterator that allows us to generate values one at a time instead of storing all values in memory.

#"A generator is a special type of iterator that generates values lazily, one at a time, using the yield keyword."

#! The function remembers where it stopped!
def my_numbers():
    yield 10
    yield 20
    yield 30
    yield 40

numbers = my_numbers()
print(type(numbers)) #<class 'generator'>
print(numbers) #<generator object my_numbers at 0x7f758b146140>
print(next(numbers)) # 10
print(next(numbers)) # 20
print(next(numbers)) # 30
print(next(numbers)) # 40
# print(next(numbers)) #!StopIteration error

#* `return` sends a value back and ends the function.
#* `yield` sends a value back but pauses the function, preserving its state.

def number_list():

    return 1

n = number_list()
print(type(n)) #<class 'int'>
print(n) # 1

def generator(num):
    for i in range(1, num+1):
        yield i

n = generator(3)
print(next(n))
print(next(n))
print(next(n))