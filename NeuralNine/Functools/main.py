from functools import partial


# ==================================================
# 1. BASIC COMPARISON FUNCTION
# ==================================================

print("\n" + "=" * 60)
print("1. BASIC COMPARISON FUNCTION")
print("=" * 60)

# Function that checks whether a is greater than b.
# Returns True if a > b, otherwise returns False.
def greater_than(a, b):
    return a > b


# Test the function with different values.
print("Is 10 greater than 20 ?:", greater_than(10, 20))
print("Is 20 greater than 20 ?:", greater_than(20, 20))
print("Is 20 greater than 10 ?:", greater_than(20, 10))


# ==================================================
# 2. USING A LAMBDA FUNCTION
# ==================================================

print("\n" + "=" * 60)
print("2. USING A LAMBDA FUNCTION")
print("=" * 60)

# Create a function that takes a number n as an argument.
# It returns a lambda function that checks whether a is greater than n.
#
# The lambda function takes one argument (a)
# and compares it with the previously defined value n.
def make_comparator(n):
    return lambda a: a > n


# Create a new comparison function.
# The value 20 is fixed as the comparison threshold.
greater_than_20 = make_comparator(20)

# Test whether different numbers are greater than 20.
print("Is 10 greater than 20 ?:", greater_than_20(10))
print("Is 20 greater than 20 ?:", greater_than_20(20))
print("Is 30 greater than 20 ?:", greater_than_20(30))


# ==================================================
# 3. USING PARTIAL() WITH ONE FIXED ARGUMENT
# ==================================================

print("\n" + "=" * 60)
print("3. USING PARTIAL() WITH ONE FIXED ARGUMENT")
print("=" * 60)

# Create a new function using partial().
# The argument b is fixed to 30.
#
# The function will now only require one argument: a.
# It will automatically compare a with 30.
greater_than_30 = partial(greater_than, b=30)

# Test whether different numbers are greater than 30.
print("Is 20 greater than 30 ?:", greater_than_30(20))
print("Is 30 greater than 30 ?:", greater_than_30(30))
print("Is 40 greater than 30 ?:", greater_than_30(40))


# ==================================================
# 4. USING PARTIAL() WITH BOTH ARGUMENTS FIXED
# ==================================================

print("\n" + "=" * 60)
print("4. USING PARTIAL() WITH BOTH ARGUMENTS FIXED")
print("=" * 60)

# Create a new function with both arguments already defined:
# a = 1
# b = 2
#
# No arguments are required when calling this function.
greater_than_no_params = partial(greater_than, a=1, b=2)

# Execute the function without passing any arguments.
# It evaluates whether 1 is greater than 2.
print("Is 1 greater than 2 ?:", greater_than_no_params())


# ==================================================
# END OF PROGRAM
# ==================================================

print("\n" + "=" * 60)
print("END OF PROGRAM")
print("=" * 60)
