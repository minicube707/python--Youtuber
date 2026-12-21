
import itertools


# ============================================================
# 1. itertools.count() - Infinite counter
# ============================================================

print("\n" + "=" * 60)
print("1. ITERTOOLS.COUNT() - INFINITE COUNTER")
print("=" * 60)

# Traditional approach using a while loop
print("\n[WHILE LOOP]")

number = 0

while True:
    print(f"Number: {number}")
    number += 2

    if number == 10:
        break


# Using range()
print("\n[RANGE]")

for number in range(0, 10, 2):
    print(f"Number: {number}")


# Using itertools.count()
print("\n[ITERTOOLS.COUNT]")

for number in itertools.count(0, 2):
    print(f"Number: {number}")

    if number == 10:
        break


# Using next() to retrieve elements manually
print("\n[COUNT + NEXT]")
counter = itertools.count(0, 2)

print(f"Next value: {next(counter)}")
print(f"Next value: {next(counter)}")
print(f"Next value: {next(counter)}")
print(f"Next value: {next(counter)}")
print(f"Next value: {next(counter)}")

# Convert range() into a list
print("\n[RANGE AS A LIST]")
print(list(range(0, 10, 2)))


# ============================================================
# 2. itertools.cycle() - Infinite repetition
# ============================================================

print("\n" + "=" * 60)
print("2. ITERTOOLS.CYCLE() - INFINITE REPETITION")
print("=" * 60)

elements = ["A", 20, 4.5, True]

# Traditional iteration over a list
print("\n[STANDARD FOR LOOP]")

for element in elements:
    print(f"Element: {element}")


# Using itertools.cycle()
print("\n[ITERTOOLS.CYCLE - 10 ITERATIONS]")

for index, element in enumerate(itertools.cycle(elements), start=1):
    print(f"Iteration {index}: {element}")

    if index == 10:
        break


# Using next() to retrieve elements manually
print("\n[CYCLE + NEXT]")
my_cycle = itertools.cycle(elements)

print(f"Next value: {next(my_cycle)}")
print(f"Next value: {next(my_cycle)}")
print(f"Next value: {next(my_cycle)}")
print(f"Next value: {next(my_cycle)}")
print(f"Next value: {next(my_cycle)}")

# ============================================================
# 3. itertools.product() - Cartesian product
# ============================================================

print("\n" + "=" * 60)
print("3. ITERTOOLS.PRODUCT() - CARTESIAN PRODUCT")
print("=" * 60)

numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]

# Traditional approach using nested loops
print("\n[NESTED LOOPS]")

products = []

for number1 in numbers1:
    for number2 in numbers2:
        products.append((number1, number2))

print(f"First list: {numbers1}")
print(f"Second list: {numbers2}")
print(f"All possible pairs: {products}")


# Using itertools.product()
print("\n[ITERTOOLS.PRODUCT]")
result = list(itertools.product(numbers1, numbers2))

print(f"All possible pairs: {result}")
print(f"Number of pairs: {len(result)}")


# ============================================================
# 4. itertools.permutations() - All possible arrangements
# ============================================================

print("\n" + "=" * 60)
print("4. ITERTOOLS.PERMUTATIONS() - PERMUTATIONS")
print("=" * 60)

elements = ["A", "B", "C", "D", "E"]

# All possible arrangements using all elements
print("\n[ALL PERMUTATIONS]")
permutations = list(itertools.permutations(elements))

print(f"Elements: {elements}")
print(f"Permutations: {permutations}")
print(f"Total permutations: {len(permutations)}")


# Arrangements containing only 3 elements
print("\n[PERMUTATIONS OF 3 ELEMENTS]")
permutations_3 = list(itertools.permutations(elements, 3))

print(f"Permutations: {permutations_3}")
print(f"Total permutations: {len(permutations_3)}")


# ============================================================
# 5. itertools.combinations() - Combinations without repetition
# ============================================================

print("\n" + "=" * 60)
print("5. ITERTOOLS.COMBINATIONS() - COMBINATIONS")
print("=" * 60)

# Generate all possible groups of 3 elements
# The order does not matter
# Each element can only be selected once

print("\n[COMBINATIONS OF 3 ELEMENTS]")
combinations = list(itertools.combinations(elements, 3))

print(f"Elements: {elements}")
print(f"Combinations: {combinations}")
print(f"Total combinations: {len(combinations)}")


# ============================================================
# 6. itertools.combinations_with_replacement()
# ============================================================

print("\n" + "=" * 60)
print("6. COMBINATIONS WITH REPLACEMENT")
print("=" * 60)

# Generate all possible groups of 3 elements
# The order does not matter
# Elements can be selected multiple times

print("\n[COMBINATIONS WITH REPLACEMENT]")
combinations_repeated = list(itertools.combinations_with_replacement(elements, 3))

print(f"Elements: {elements}")
print(f"Combinations: {combinations_repeated}")
print(f"Total combinations: {len(combinations_repeated)}")


# ============================================================
# END OF DEMONSTRATION
# ============================================================

print("\n" + "=" * 60)
print("END OF ITERTOOLS DEMONSTRATION")
print("=" * 60)
