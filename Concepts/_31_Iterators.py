numbers = [10, 20, 30, 40]
my_iterator = iter(numbers)
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
# print(next(my_iterator)) #!Stopiteration error - This exception tells Python that there are no more elements.

for i in my_iterator:
    print("i = ",i) # this will not run because the iterator is present already at the last index since we iterated above

