numbers = [10, 20, 30, 40]

for i in range(0, len(numbers)): #For loop: When you write another for loop, Python calls iter(numbers) again and gets a new iterator starting from the beginning.
    print(numbers[i]) 

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
# print(next(my_iterator)) #!Stopiteration error - This exception tells Python that there are no more elements.

for i in my_iterator:
    print("i = ",i) #It prints nothing because the iterator has already returned all its elements.
#! The for loop does not automatically reset an existing iterator.

#Create your own iterator
#* __iter__() – Returns the iterator object.
#* __next__() – Returns the next value.


class MyNumbers:

    def __init__(self, limit):
        self.limit = limit
        self.current = 1  # Tracks the next number to generate

    def __iter__(self):
        # Returns the iterator object itself.
        # This class acts as both iterable and iterator.
        return self

    def __next__(self):
        # Check whether the current number is within the limit.
        if self.current <= self.limit:

            # Store the current number before incrementing.
            value = self.current

            # Move to the next number for the next __next__() call.
            self.current += 1

            # Return one number at a time.
            return value

        # Signal that no more elements are available.
        raise StopIteration


numbers = MyNumbers(3)

# The for loop repeatedly calls next() until StopIteration occurs.
for num in numbers:
    print(num)
