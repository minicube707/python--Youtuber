
import time
from functools import wraps

from practical_example import my_logger, my_timer
from practical_example2 import my_logger_wraps, my_timer_wraps


# --------------------------------------------------
# 1. CLOSURES: INNER FUNCTIONS AND OUTER FUNCTIONS
# --------------------------------------------------

# The inner function can access variables from the outer function.
# This is called a closure.

print("\n--------------------------------------------------")
print("1. CLOSURES: INNER FUNCTIONS AND OUTER FUNCTIONS")
print("--------------------------------------------------")

def outer_function1():
    message = 'Hi'

    def inner_function():
        print(message)

    # Execute the inner function immediately
    return inner_function()


def outer_function2():
    message = 'Ha'

    def inner_function():
        print(message)

    # Return the inner function without executing it
    return inner_function


def outer_function3(msg):
    message = msg

    def inner_function():
        print(message)

    # Return a closure that remembers the message variable
    return inner_function


# Execute the inner function inside outer_function1
outer_function1()

# Store the returned inner function
my_func = outer_function2()

# Execute the stored function multiple times
my_func()
my_func()
my_func()

# Create two different closures with different messages
hello_func = outer_function3('Hello')
world_func = outer_function3('World')

hello_func()
world_func()


# --------------------------------------------------
# 2. FIRST DECORATOR: BASIC DECORATOR
# --------------------------------------------------

# A decorator takes a function as an argument,
# adds extra functionality and returns a new function.

print("\n--------------------------------------------------")
print("2. FIRST DECORATOR: BASIC DECORATOR")
print("--------------------------------------------------")

def decorator_function1(original_function):

    def wrapper_function1():
        # Execute additional code before the original function
        print(f'Wrapper executed this before {original_function.__name__}')

        # Execute the original function
        return original_function()

    return wrapper_function1


def display1():
    print('Display function ran\n')


# Apply the decorator manually
decorator_display = decorator_function1(display1)
decorator_display()


# Apply the decorator using the @ syntax
@decorator_function1
def display2():
    print('Display function ran again\n')


display2()


# --------------------------------------------------
# 3. DECORATORS WITH FUNCTION ARGUMENTS
# --------------------------------------------------

print("\n--------------------------------------------------")
print("3. DECORATORS WITH FUNCTION ARGUMENTS")
print("--------------------------------------------------")

def display_info1(name, age):
    print(f'Display_info ran with arguments ({name}, {age})')


display_info1('John', 25)


# *args and **kwargs allow the wrapper to accept
# any number of positional and keyword arguments.


def decorator_function2(original_function):

    def wrapper_function2(*args, **kwargs):

        # Display the name of the original function
        print(f'Wrapper executed this before {original_function.__name__}\n')

        # Forward all arguments to the original function
        return original_function(*args, **kwargs)

    return wrapper_function2


@decorator_function2
def display_info2(name, age):
    print(f'Display_info ran with arguments ({name}, {age})')


display_info2('John', 25)
display_info2(name='Hank', age=30)


# --------------------------------------------------
# 4. CLASS DECORATORS
# --------------------------------------------------

# A class can also be used as a decorator.
# The __call__ method makes an instance callable like a function.

print("\n--------------------------------------------------")
print("4. CLASS DECORATORS")
print("--------------------------------------------------")

class decorator_class:

    def __init__(self, original_function):
        # Store the original function inside the instance
        self.original_function = original_function

    def __call__(self, *args, **kwargs):

        # Execute additional code before the original function
        print(
            f'Class decorator executed this before '
            f'{self.original_function.__name__}'
        )

        # Call the original function and return its result
        return self.original_function(*args, **kwargs)


@decorator_class
def display3():
    print('Display function ran for sure\n')


@decorator_class
def display_info3(name, age):
    print(f'Display_info ran with arguments ({name}, {age})')


display3()
display_info3('John', 25)


# --------------------------------------------------
# 5. USING DECORATORS
# --------------------------------------------------

# Import and use decorators defined in another Python file.

print("\n--------------------------------------------------")
print("5. USING DECORATORS")
print("--------------------------------------------------")

@my_logger
def display_info4(name, age):
    print(f'Display_info ran with arguments ({name}, {age})')


display_info4('John', 25)
display_info4('Hank', 30)


# --------------------------------------------------
# 6. TIMER DECORATOR
# --------------------------------------------------

# Measure how long a function takes to execute.

print("\n--------------------------------------------------")
print("6. TIMER DECORATOR")
print("--------------------------------------------------")

@my_timer
def display_info5(name, age):
    time.sleep(1)
    print(f'Display_info ran with arguments ({name}, {age})')


display_info5('John', 25)


# --------------------------------------------------
# 7. STACKING MULTIPLE DECORATORS
# --------------------------------------------------

# Multiple decorators can be applied to the same function.
# The bottom decorator is applied first.

print("\n--------------------------------------------------")
print("7. STACKING MULTIPLE DECORATORS")
print("--------------------------------------------------")

@my_logger
@my_timer
def display_info6(name, age):
    time.sleep(1)
    print(f'Display_info ran with arguments ({name}, {age})')


display_info6('John', 25)


# Equivalent to:
# display_info6 = my_logger(my_timer(display_info1))

print()
display_info7 = my_logger(my_timer(display_info1))
display_info7('Hank', 25)


# --------------------------------------------------
# 8. THE PROBLEM WITH __name__
# --------------------------------------------------

# Without functools.wraps, the decorated function
# loses some of its original metadata.


print("\n--------------------------------------------------")
print("THE PROBLEM WITH __name__")
print("--------------------------------------------------")

display_info8 = my_timer(display_info1)

print(display_info8.__name__)


# --------------------------------------------------
# 9. USING FUNCTOOLS.WRAPS
# --------------------------------------------------

# @wraps preserves the original function's metadata,
# including its name, docstring and other attributes.

print("\n--------------------------------------------------")
print("9. USING FUNCTOOLS.WRAPS")
print("--------------------------------------------------")

display_info9 = my_timer_wraps(display_info1)

print(display_info9.__name__)

display_info9('Hank', 30)


# --------------------------------------------------
# 10. STACKING DECORATORS WITH FUNCTOOLS.WRAPS
# --------------------------------------------------

# Using wraps ensures that metadata is preserved
# even when multiple decorators are stacked.

print("\n--------------------------------------------------")
print("10. STACKING DECORATORS WITH FUNCTOOLS.WRAPS")
print("--------------------------------------------------")

@my_logger_wraps
@my_timer_wraps
def display_info10(name, age):
    time.sleep(1)

    print(f'Display_info ran with arguments ({name}, {age})')


display_info10('Tom', 22)
