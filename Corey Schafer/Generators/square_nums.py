
# 1. Regular function: returns a complete list
def square_numbers(nums):
    return [num ** 2 for num in nums]


# 2. Generator function: yields one value at a time
def square_numbers_generator(nums):
    for num in nums:
        yield num ** 2


# 3. Using a regular function
my_nums = square_numbers([1, 2, 3, 4, 5])

print("Regular function:")
print(my_nums)


# 4. Using next() with a generator
my_nums = square_numbers_generator([1, 2, 3, 4, 5])

print("\nGenerator with next():")
print(next(my_nums))
print(next(my_nums))
print(next(my_nums))
print(next(my_nums))
print(next(my_nums))

# 5. Handling StopIteration
try:
    print(next(my_nums))
except StopIteration as error:
    print("Error:", repr(error))
    print("Error type:", type(error).__name__)


# 6. Iterating over a generator with a for loop
my_nums = square_numbers_generator([1, 2, 3, 4, 5])

print("\nGenerator with a for loop:")
for num in my_nums:
    print(num)


# 7. List comprehension
my_nums = [num ** 2 for num in range(1, 6)]

print("\nList comprehension:")
print(my_nums)


# 8. Generator expression
my_nums = (num ** 2 for num in range(1, 6))

print("\nObject generator:")
print(my_nums)

print("\nGenerator expression:")
for num in my_nums:
    print(num)


# 9. Converting a generator into a list
my_nums = (num ** 2 for num in range(1, 6))

print("\nGenerator converted into a list:")
print(list(my_nums))
