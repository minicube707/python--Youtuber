from functools import reduce

# ==================================================
# 1. LAMBDA FUNCTIONS
# ==================================================

# A lambda function is a small anonymous function.
# It can take any number of arguments but has only one expression.

# Increment a number by 1
add_one = lambda x: x + 1

result = add_one(1)
print("\nLambda function:")
print("Add one:", result)


# Add two numbers using a lambda function
add = lambda x, y: x + y

result = add(2, 7)
print("Lambda addition:", result)


# The same operation using a regular function
def add_function(x, y):
    """Return the sum of two numbers."""
    return x + y


result = add_function(2, 7)
print("Regular function addition:", result)


# ==================================================
# 2. MAP() FUNCTION
# ==================================================

# map() applies a function to every element in an iterable.
# It returns a map object, so we convert it into a list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# Define a regular function to calculate the square
def square(x):
    return x ** 2


# Apply the square function using map()
squared_numbers = list(map(square, numbers))
print("\nMap function:")
print("Squared numbers (function):", squared_numbers)


# Perform the same operation using a lambda function
squared_numbers = list(map(lambda x: x ** 2, numbers))
print("Squared numbers (lambda):", squared_numbers)


# ==================================================
# 3. FILTER() FUNCTION
# ==================================================

# filter() selects elements that satisfy a given condition.
# Here, we keep only even numbers (numbers divisible by 2).

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("\nFilter function:")
print("Even numbers:", even_numbers)


# ==================================================
# 4. SORTED() FUNCTION WITH LAMBDA
# ==================================================

# sorted() returns a new sorted list.
# The key argument defines which value should be used for sorting.

values = [
    (1, 'b', "hello"),
    (2, 'a', "world"),
    (3, 'c', "ok")
]


# Sort tuples alphabetically using the second element (index 1)
sorted_values = sorted(values, key=lambda x: x[1])
print("\nSorted function:")
print("Sorted by second element:", sorted_values)


# Sort tuples using the concatenation of the second and third elements
sorted_values = sorted(values, key=lambda x: x[1] + x[2])

print("Sorted by concatenated strings:", sorted_values)


# ==================================================
# 5. REDUCE() FUNCTION
# ==================================================

# reduce() applies a function cumulatively to the elements
# of an iterable, reducing them to a single value.

numbers_to_reduce = [1, 2, 3, 4, 5]


# Calculate the sum of all numbers.
# The first element is used as the initial accumulator.
sum_of_numbers = reduce(
    lambda accumulator, current: accumulator + current,
    numbers_to_reduce
)
print("\nReduce function:")
print("Sum using reduce:", sum_of_numbers)


# Find the maximum value in the list.
# At each iteration, keep the largest value.
max_value = reduce(
    lambda accumulator, current:
        accumulator if accumulator > current else current,
    numbers_to_reduce
)

print("Maximum value using reduce:", max_value)


# ==================================================
# 6. DICTIONARY COMPREHENSION WITH LAMBDA
# ==================================================

# Create a dictionary where:
# - Keys are numbers from 0 to 4.
# - Values are the squares of their corresponding keys.

squared_dictionary = {
    x: (lambda n: n ** 2)(x)
    for x in range(5)
}
print("\nDictionary function:")
print("Squared dictionary:", squared_dictionary)
