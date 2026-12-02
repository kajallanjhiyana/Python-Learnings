# *args
# - *args accepts any number of positional arguments.
# - Python collects those arguments into a tuple.
# - You can loop through that tuple.

def add(*args):
    print(args)

add(10, 20, 30, 40, 50)

# **kwargs
# **kwargs accepts multiple keyword arguments.
# Python collects them into a dictionary.
# The keys are parameter names.
# The values are the supplied values.

def student(**kwargs):
    print(kwargs)

student(
    name="Rahul",
    age=22,
    course="Python",
    city="Bengaluru"
)

#* Keyword-only arguments



#* Positional-only arguments



# * Parameter order