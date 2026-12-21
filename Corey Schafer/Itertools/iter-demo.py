import itertools
import operator


# ==========================================
# 1. COUNT
# ==========================================

# count() creates an infinite iterator.
# It starts at 0 by default and increments by 1.

print("\n==========================================")
print("1. COUNT")
print("==========================================")

counter = itertools.count()

print("\nCOUNT:")
for num in counter:
    print(num)

    if num == 10:
        break

# The iterator remembers its current position.
# It continues from 11 after the previous loop.

print("\nRESUMING COUNT:")
print(next(counter))
print(next(counter))
print(next(counter))
print(next(counter))


# Define a custom starting value and step
counter = itertools.count(start=5, step=5)

print("\nCOUNT WITH A CUSTOM STEP:")
print(next(counter))  # 5
print(next(counter))  # 10
print(next(counter))  # 15
print(next(counter))  # 20


# The step can also be negative or a float
counter = itertools.count(start=5, step=-2.5)

print("\nCOUNT WITH A NEGATIVE FLOAT STEP:")
print(next(counter))  # 5
print(next(counter))  # 2.5
print(next(counter))  # 0.0
print(next(counter))  # -2.5


# ==========================================
# 2. ZIP AND ZIP_LONGEST
# ==========================================

# count() can be useful to generate indexes.
# zip() stops when the shortest iterable is exhausted.

print("\n==========================================")
print("2. ZIP AND ZIP_LONGEST")
print("==========================================")

data = [100, 200, 300, 400]

print("\nZIP WITH COUNT:")
daily_data = list(zip(itertools.count(), data))
print(daily_data)


# range() can also generate indexes.
# Only the first four values are used because data has 4 items.

print("\nZIP WITH RANGE:")
daily_data = list(zip(range(10), data))
print(daily_data)


# zip_longest() continues until the longest iterable is exhausted.
# Missing values are replaced with None by default.

print("\nZIP LONGEST:")
daily_data = list(itertools.zip_longest(range(10), data))
print(daily_data)


# You can define a custom fill value.

daily_data = list(itertools.zip_longest(range(10), data, fillvalue="Missing"))
print(daily_data)


# ==========================================
# 3. CYCLE
# ==========================================

# cycle() repeats an iterable indefinitely.
# It remembers the original elements and cycles through them.

print("\n==========================================")
print("3. CYCLE")
print("==========================================")

counter = itertools.cycle([1, 2, 3])

print("\nCYCLE WITH NUMBERS:")
for _ in range(8):
    print(next(counter))


# Cycle also works with strings and other iterables.
counter = itertools.cycle(("On", "Off"))

print("\nCYCLE WITH STRINGS:")
for _ in range(6):
    print(next(counter))


# ==========================================
# 4. REPEAT
# ==========================================

# repeat() returns the same value indefinitely
# when no times argument is provided.

print("\n==========================================")
print("4. REPEAT")
print("==========================================")

counter = itertools.repeat(2)

print("\nINFINITE REPEAT:")
for _ in range(4):
    print(next(counter))


# You can limit the number of repetitions using times.
counter = itertools.repeat(2, times=3)

print("\nFINITE REPEAT:")
while True:
    try:
        print(next(counter))

    except StopIteration as e:
        print("Error:", repr(e))
        print("Error type:", type(e).__name__)
        break


# ==========================================
# 5. MAP AND STARMAP
# ==========================================

# repeat() can be combined with map().
# Here, pow() receives two arguments:
# One from range() and one from repeat().

print("\n==========================================")
print("5. MAP AND STARMAP")
print("==========================================")

square = map(pow, range(10), itertools.repeat(2))

print("\nMAP WITH REPEAT:")
print(list(square))


# starmap() unpacks each tuple into separate arguments.
# Each tuple contains the arguments passed to pow().
square = itertools.starmap(pow, [(0, 2), (1, 2), (2, 2)])

print("\nSTARMAP:")
print(list(square))


# ==========================================
# 6. COMBINATIONS
# ==========================================

print("\n==========================================")
print("6. COMBINATIONS")
print("==========================================")

letters = ["a", "b", "c", "d"]

# combinations() generates all possible groups
# of a given size without repeating elements.
# The original order is preserved.

result = itertools.combinations(letters, 2)

print("\nCOMBINATIONS:")
for item in result:
    print(item)


# ==========================================
# 7. PERMUTATIONS
# ==========================================

# permutations() generates all possible arrangements.
# Unlike combinations, the order matters.

print("\n==========================================")
print("7. PERMUTATIONS")
print("==========================================")

result = itertools.permutations(letters, 2)

print("\nPERMUTATIONS:")
for item in result:
    print(item)


# ==========================================
# 8. PRODUCT
# ==========================================

print("\n==========================================")
print("8. PRODUCT")
print("==========================================")

numbers = [0, 1, 2, 3]

# product() generates the Cartesian product.
# repeat=4 means each tuple contains 4 elements.
# The number of results is 4 ** 4 = 256.

result = itertools.product(numbers, repeat=4)

print("\nPRODUCT:")
for item in result:
    print(item)


# ==========================================
# 9. COMBINATIONS WITH REPLACEMENT
# ==========================================

# Similar to combinations(), but elements can be repeated.
# The order does not matter.

print("\n==========================================")
print("9. COMBINATIONS WITH REPLACEMENT")
print("==========================================")

result = itertools.combinations_with_replacement(numbers, 4)

print("\nCOMBINATIONS WITH REPLACEMENT:")
for item in result:
    print(item)


# ==========================================
# 10. CHAIN
# ==========================================

# chain() combines multiple iterables into one iterator.
# It processes each iterable sequentially.

print("\n==========================================")
print("10. CHAIN")
print("==========================================")

names = ["Corey", "Nicole"]

combined = itertools.chain(letters, numbers, names)

print("\nCHAIN:")
for item in combined:
    print(item)


# ==========================================
# 11. ISLICE
# ==========================================

# islice() works like slicing, but on iterators.
# It does not create a complete list in memory.

print("\n==========================================")
print("11. ISLICE")
print("==========================================")

result = itertools.islice(range(10), 5)

print("\nISLICE WITH STOP:")
for item in result:
    print(item)


# Start at index 1 and stop before index 5.
result = itertools.islice(range(10), 1, 5)

print("\nISLICE WITH START AND STOP:")
for item in result:
    print(item)


# Start at index 1, stop before index 5, and use a step of 2.
result = itertools.islice(range(10), 1, 5, 2)

print("\nISLICE WITH STEP:")
for item in result:
    print(item)


# islice() is especially useful when working with large files.
# Here, we only read the first 3 lines.

print("\nREADING THE FIRST 3 LINES:")

with open("test.log", "r") as f:
    header = itertools.islice(f, 3)

    for line in header:
        print(line, end="")


# ==========================================
# 12. COMPRESS
# ==========================================

# compress() filters elements based on a collection of selectors.
# Only elements with a True selector are returned.

print("\n==========================================")
print("12. COMPRESS")
print("==========================================")

selectors = [True, True, False, True]

result = itertools.compress(letters, selectors)

print("\nCOMPRESS:")
for item in result:
    print(item)


# ==========================================
# 13. FILTER AND FILTERFALSE
# ==========================================

print("\n==========================================")
print("13. FILTER AND FILTERFALSE")
print("==========================================")

numbers = [0, 1, 2, 3]


# Function used to test each element.
def lt_2(n):
    return n < 2


# filter() returns elements for which the function is True.
result = filter(lt_2, numbers)

print("\nFILTER:")
for item in result:
    print(item)


# filterfalse() does the opposite.
# It returns elements for which the function is False.

result = itertools.filterfalse(lt_2, numbers)

print("\nFILTERFALSE:")
for item in result:
    print(item)


# ==========================================
# 14. DROPWHILE AND TAKEWHILE
# ==========================================

print("\n==========================================")
print("14. DROPWHILE AND TAKEWHILE")
print("==========================================")

numbers = [0, 1, 2, 3, 2, 1, 0]


# filterfalse() checks every element independently.
# It returns every element that does not satisfy the condition.

result = itertools.filterfalse(lt_2, numbers)

print("\nFILTERFALSE AGAIN:")
for item in result:
    print(item)


# dropwhile() skips elements while the condition is True.
# Once the condition becomes False, it returns everything else.
# It does not check the condition again.

result = itertools.dropwhile(lt_2, numbers)

print("\nDROPWHILE:")
for item in result:
    print(item)


# takewhile() returns elements while the condition is True.
# It stops as soon as the condition becomes False.

result = itertools.takewhile(lt_2, numbers)

print("\nTAKEWHILE:")
for item in result:
    print(item)


# ==========================================
# 15. ACCUMULATE
# ==========================================

# accumulate() returns running totals by default.

print("\n==========================================")
print("15. ACCUMULATE")
print("==========================================")

numbers = [0, 1, 2, 3, 2, 1, 0]

result = itertools.accumulate(numbers)

print("\nACCUMULATE (SUM):")
for item in result:
    print(item)


# You can provide a different function.
# operator.mul performs multiplication instead of addition.

numbers = [1, 2, 3, 2, 1, 0]

result = itertools.accumulate(numbers, operator.mul)

print("\nACCUMULATE (MULTIPLICATION):")
for item in result:
    print(item)


# ==========================================
# 16. GROUPBY
# ==========================================

print("\n==========================================")
print("16. GROUPBY")
print("==========================================")

people = [
    {
        "name": "John Doe",
        "city": "Gotham",
        "state": "NY"
    },
    {
        "name": "Jane Doe",
        "city": "Kings Landing",
        "state": "NY"
    },
    {
        "name": "Corey Schafer",
        "city": "Boulder",
        "state": "CO"
    },
    {
        "name": "Al Einstein",
        "city": "Denver",
        "state": "CO"
    },
    {
        "name": "John Henry",
        "city": "Hinton",
        "state": "WV"
    },
    {
        "name": "Randy Moss",
        "city": "Rand",
        "state": "WV"
    },
    {
        "name": "Nicole K",
        "city": "Asheville",
        "state": "NC"
    },
    {
        "name": "Jim Doe",
        "city": "Charlotte",
        "state": "NC"
    },
    {
        "name": "Jane Taylor",
        "city": "Faketown",
        "state": "NC"
    }
]


# Return the state of each person.
def get_state(person):
    return person["state"]


# groupby() groups consecutive elements with the same key.
# Important: the data should be sorted by the grouping key
# if you want all elements with the same key in one group.

person_group = itertools.groupby(people, get_state)

print("\nGROUPBY:")

for key, group in person_group:
    print(key)

    for person in group:
        print(person)

    print()


# ==========================================
# 17. GROUPBY WITH LEN()
# ==========================================

# Convert each group into a list before using it.
# This is necessary because groupby() returns iterators
# that are consumed when you iterate over them.

print("\n==========================================")
print("17. GROUPBY WITH LEN()")
print("==========================================")

person_group = itertools.groupby(people, get_state)

print("\nGROUPBY WITH GROUP LENGTH:")

for key, group in person_group:

    group_list = list(group)
    print(key, len(group_list))

    for person in group_list:
        print(person)

    print()


# ==========================================
# 18. TEE
# ==========================================

# tee() creates multiple independent iterators
# from a single iterator.

print("\n==========================================")
print("18. TEE")
print("==========================================")

person_group = itertools.groupby(people, get_state)

copy1, copy2 = itertools.tee(person_group, 2)

print("\nTEE - FIRST ITERATOR:")
for key, group in copy1:
    print(key, list(group))


print("\nTEE - SECOND ITERATOR:")
for key, group in copy2:
    print(key, list(group))
