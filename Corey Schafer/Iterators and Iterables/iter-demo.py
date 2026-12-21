
# ==========================================
# 1. ITERABLES
# ==========================================

print("\n==========================================")
print("1. ITERABLES")
print("==========================================")

nums = [1, 2, 3]

# An iterable is an object that can return an iterator.
# Examples: lists, tuples, strings, dictionaries, sets...

print("\nITERABLE:")
print(nums)

# A for loop automatically calls iter() and next()
for num in nums:
    print(num)

# Check the methods and attributes available on a list
print("\nList methods:")
print(dir(nums))

# Get an iterator from the iterable
i_nums = iter(nums)

# iter(nums) is equivalent to nums.__iter__()
print("\nITERATOR:")
print(i_nums)

print("\nIterator methods:")
print(dir(i_nums))


# ==========================================
# 2. ITERATORS
# ==========================================

# Iterators move forward only.
# They cannot be reset automatically.
# Once exhausted, they cannot produce more items.
# A new iterator must be created to start over.

# An iterator remembers its current position.
# next() returns the next available item.

print("\n==========================================")
print("2. ITERATORS")
print("==========================================")

print("\nGETTING ITEMS FROM THE ITERATOR:")
print(next(i_nums))  # 1
print(next(i_nums))  # 2
print(next(i_nums))  # 3

# The iterator is now exhausted.
# Calling next() again would raise StopIteration.

# Create a new iterator to start from the beginning
i_nums = iter(nums)

print("\nITERATING WITH A WHILE LOOP:")

while True:
    try:
        print(next(i_nums))

    except Exception as e:
        print("Error:", repr(e))
        print("Error type:", type(e).__name__)
        break


# ==========================================
# 3. CREATING OUR OWN ITERATOR
# ==========================================

print("\n==========================================")
print("3. CREATING OUR OWN ITERATOR")
print("==========================================")

class MyRange:

    def __init__(self, start, end):
        self.value = start
        self.end = end

    # Returns the iterator object itself
    def __iter__(self):
        return self

    # Defines how to retrieve the next item
    def __next__(self):

        # Stop iteration when the end is reached
        if self.value >= self.end:
            raise StopIteration

        current = self.value
        self.value += 1

        return current


print("\nCUSTOM ITERATOR:")
nums = MyRange(1, 10)

# A for loop automatically calls iter() and next()
for num in nums:
    print(num)


# Create a new instance because the previous iterator is exhausted
nums = MyRange(1, 10)

print("\nMANUALLY CALLING NEXT():")
print(next(nums))  # 1
print(next(nums))  # 2
print(next(nums))  # 3
print(next(nums))  # 4


# ==========================================
# 4. GENERATORS
# ==========================================

# A generator is a simpler way to create an iterator.
# The yield keyword returns a value and remembers the state.

print("\n==========================================")
print("4. GENERATORS")
print("==========================================")

def my_range(start, end):

    current = start

    while current < end:
        yield current
        current += 1


print("\nGENERATOR:")
nums = my_range(1, 10)

# A generator is an iterator
print("Is it an iterator?", iter(nums) is nums)

print("\nMANUALLY CALLING NEXT():")
print(next(nums))  # 1
print(next(nums))  # 2
print(next(nums))  # 3
print(next(nums))  # 4

# The for loop continues from where next() stopped
print("\nCONTINUING WITH A FOR LOOP:")

for num in nums:
    print(num)



# ==========================================
# 5. INFINITE GENERATORS
# ==========================================

# An infinite generator produces values indefinitely.
# It does not have a predefined stopping condition.

print("\n==========================================")
print("5. INFINITE GENERATORS")
print("==========================================")

def my_range_endless(start):

    current = start

    while True:
        yield current
        current += 1


print("\nINFINITE GENERATOR:")

nums = my_range_endless(1)

# The generator continues producing values until we stop it manually.
for num in nums:
    print(num)

    if num == 10:
        break

# The generator is paused after yielding 10.
# Calling next() resumes execution from that point.

print("\nRESUMING THE GENERATOR:")

print(next(nums))  # 11
print(next(nums))  # 12
print(next(nums))  # 13


# ==========================================
# 6. IMPORTANT DIFFERENCES
# ==========================================

# An iterable can create a new iterator whenever needed.
# An iterator remembers its state and gets exhausted.
# A generator is an iterator created using yield.

print("\n==========================================")
print("6. IMPORTANT DIFFERENCES")
print("==========================================")

print("\nITERABLE VS ITERATOR:")

my_list = [1, 2, 3]
my_iterator = iter(my_list)

print("Is the list iterable?", hasattr(my_list, "__iter__"))
print("Is the list an iterator?", hasattr(my_list, "__next__"))

print("Is the iterator iterable?", hasattr(my_iterator, "__iter__"))
print("Is the iterator an iterator?", hasattr(my_iterator, "__next__"))
