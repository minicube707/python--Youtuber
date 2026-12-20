from itertools import count, repeat, cycle, accumulate, chain, compress, pairwise, product, permutations, combinations, islice
from operator import mul


# ============================================================
# 1. ITERABLES AND ITERATORS
# ============================================================

def iterator_basics():

    print("\n--- ITERABLES AND ITERATORS ---")

    # An iterable is an object that can return an iterator.
    # Examples: list, tuple, string, range, dictionary.
    r = range(1, 10)

    print("Iterable:", r)

    # iter() calls the object's __iter__() method.
    # It returns an iterator.
    i = iter(r)

    print("Iterator:", i)

    # next() calls the iterator's __next__() method.
    # It returns the next available element.
    print("\nCall next():")

    print(next(i))
    print(next(i))
    print(next(i))

    # A for loop automatically calls next()
    # until the iterator raises StopIteration.

    print("\nRemaining elements using for loop:")

    for x in i:
        print(x)

    # The iterator is now exhausted.
    # Calling next() again raises StopIteration.
    print("\nTry next() on an exhausted iterator:")

    try:
        next(i)

    except StopIteration as e:
        print("Error:", repr(e))
        print("Error type:", type(e).__name__)

    # IMPORTANT:
    # list(iterator) consumes the entire iterator.
    # Create a new iterator if you need to reuse it.


# ============================================================
# 2. INFINITE ITERATORS
# ============================================================

# Infinite iterators do not have a natural stopping point.
# Always use break, islice(), or another stopping condition.


# ------------------------------------------------------------
# COUNT
# ------------------------------------------------------------

def count_example(start, step, limit):

    print("\n--- COUNT ---")

    # Mathematical formula:
    # a(n) = start + n * step
    #
    # Generates an arithmetic progression.
    #
    # Example:
    # start = 10, step = 5
    # 10, 15, 20, 25, 30...

    counter = count(start, step)

    # islice() limits the number of generated elements.
    for value in islice(counter, limit):
        print(value)


# ------------------------------------------------------------
# REPEAT
# ------------------------------------------------------------

def repeat_example(element, max_repeats):

    print("\n--- REPEAT ---")

    # Repeats the same element a specified number of times.
    #
    # Example:
    # repeat("hello", 3)
    # hello, hello, hello

    repeater = repeat(element, max_repeats)

    for value in repeater:
        print(value)


# ------------------------------------------------------------
# CYCLE
# ------------------------------------------------------------

def cycle_example(elements, limit):

    print("\n--- CYCLE ---")

    # Repeats an iterable indefinitely.
    #
    # Example:
    # ABC -> ABCABCABC...
    #
    # cycle() stores the elements so they can be repeated.

    cycler = cycle(elements)

    for value in islice(cycler, limit):
        print(value, end=" ")

    print()


# ============================================================
# 3. TERMINATING ITERATORS
# ============================================================

# Terminating iterators eventually reach the end
# of their input iterable.


# ------------------------------------------------------------
# ACCUMULATE
# ------------------------------------------------------------

def accumulate_example(elements):

    print("\n--- ACCUMULATE ---")

    # Calculates running totals.
    #
    # Mathematical formula:
    # S(n) = x(1) + x(2) + ... + x(n)
    #
    # Example:
    # [1, 2, 3, 4]
    # [1, 3, 6, 10]

    running_sum = accumulate(elements)
    print("Running sum:", list(running_sum))

    # You can also specify another operation.
    # Here we calculate running products.

    running_product = accumulate(elements, mul)
    print("Running product:", list(running_product))


# ------------------------------------------------------------
# CHAIN
# ------------------------------------------------------------

def chain_example(elements1, elements2):

    print("\n--- CHAIN ---")

    # Combines multiple iterables into one iterator.
    #
    # Example:
    # [1, 2] + [3, 4]
    # [1, 2, 3, 4]
    #
    # Does not create nested lists.

    chained = chain(elements1, elements2)
    print(list(chained))


# ------------------------------------------------------------
# CHAIN.FROM_ITERABLE
# ------------------------------------------------------------

def chain_from_iterable_example(iterable):

    print("\n--- CHAIN FROM ITERABLE ---")

    # Flattens one level of nested iterables.
    #
    # Example:
    # [[1, 2], [3, 4]]
    # [1, 2, 3, 4]

    chained = chain.from_iterable(iterable)
    print(list(chained))


# ------------------------------------------------------------
# COMPRESS
# ------------------------------------------------------------

def compress_example(data, selectors):

    print("\n--- COMPRESS ---")

    # Selects elements based on corresponding boolean selectors.
    #
    # True  = Keep the element
    # False = Ignore the element
    #
    # Example:
    # data      = ["A", "B", "C"]
    # selectors = [True, False, True]
    # result    = ["A", "C"]

    compressed = compress(data, selectors)
    print(list(compressed))


# ------------------------------------------------------------
# PAIRWISE
# ------------------------------------------------------------

def pairwise_example(iterable):

    print("\n--- PAIRWISE ---")

    # Returns consecutive overlapping pairs.
    #
    # Example:
    # [1, 2, 3, 4]
    # [(1, 2), (2, 3), (3, 4)]
    #
    # Number of pairs = N - 1
    # When N >= 1.

    paired = pairwise(iterable)
    print(list(paired))


# ============================================================
# 4. COMBINATORIC ITERATORS
# ============================================================

# These iterators generate combinations of elements.
# They are useful in mathematics, probability and statistics.


# ------------------------------------------------------------
# PRODUCT
# ------------------------------------------------------------

def product_example(iterable1, iterable2):

    print("\n--- PRODUCT ---")

    # Cartesian product of two iterables.
    #
    # Mathematical formula:
    # Number of pairs = N * M
    #
    # Every element of the first iterable is paired
    # with every element of the second iterable.
    #
    # Example:
    # [1, 2] x ["A", "B"]
    # [(1, "A"), (1, "B"), (2, "A"), (2, "B")]

    result = product(iterable1, iterable2)
    print(list(result))


# ------------------------------------------------------------
# PERMUTATIONS
# ------------------------------------------------------------

def permutations_example(iterable, size):

    print("\n--- PERMUTATIONS ---")

    # Generates ordered arrangements without replacement.
    #
    # Mathematical formula:
    # P(n, r) = n! / (n - r)!
    #
    # Where:
    # n = Total number of elements
    # r = Number of selected elements
    #
    # Order matters.
    # ("A", "B") is different from ("B", "A").

    result = permutations(iterable, size)
    print(list(result))


# ------------------------------------------------------------
# COMBINATIONS
# ------------------------------------------------------------

def combinations_example(iterable, size):

    print("\n--- COMBINATIONS ---")

    # Generates unordered selections without replacement.
    #
    # Mathematical formula:
    # C(n, r) = n! / (r! * (n - r)!)
    #
    # Where:
    # n = Total number of elements
    # r = Number of selected elements
    #
    # Order does NOT matter.
    # ("A", "B") is the same as ("B", "A").

    result = combinations(iterable, size)
    print(list(result))


# ============================================================
# 5. MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    # 1. Basic iterator concepts
    iterator_basics()

    # 2. Infinite iterators
    count_example(10, 5, 10)
    repeat_example("hello", 5)
    cycle_example("ABCDEF", 15)

    # 3. Terminating iterators
    accumulate_example([1, 2, 3, 4, 5])
    chain_example("ABC", "DEF")
    chain_from_iterable_example([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    compress_example(["A", "B", "C", "D"], [True, False, True, False])
    pairwise_example([1, 2, 3, 4, 5])

    # 4. Combinatoric iterators
    product_example([1, 2, 3], ["A", "B", "C"])
    permutations_example("ABCD", 2)
    combinations_example("ABCD", 2)
