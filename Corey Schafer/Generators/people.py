
import mem_profile
import random
import time

# Lists containing possible names and majors
names = ['John', 'Corey', 'Adam', 'Steve', 'Rick', 'Thomas']
majors = ['Math', 'Engineering', 'CompSci', 'Arts', 'Business']

# Display memory usage before creating the lists or generators
print('Memory (Before): {}Mb'.format(mem_profile.memory_usage_psutil()))


# Regular function: creates and stores all people in a list
def people_list(num_people):
    result = []

    for i in range(num_people):
        # Create a dictionary representing one person
        person = {
            'id': i,
            'name': random.choice(names),
            'major': random.choice(majors)
        }

        # Add the person to the list
        result.append(person)

    # Return the complete list containing all people
    return result


# Generator function: produces one person at a time
def people_generator(num_people):
    for i in range(num_people):
        # Create a dictionary representing one person
        person = {
            'id': i,
            'name': random.choice(names),
            'major': random.choice(majors)
        }

        # Yield one person at a time instead of storing everything
        yield person


# --------------------------------------------------
# LIST PERFORMANCE TEST
# --------------------------------------------------

# Start measuring execution time
t1_list = time.perf_counter()

# Create a list containing 10 million people
people = people_list(10_000_000)

# Stop measuring execution time
t2_list = time.perf_counter()


# Display memory usage and execution time for the list
print("\nList:")
print('Memory (After): {}Mb'.format(mem_profile.memory_usage_psutil()))
print('Took {} Seconds'.format(t2_list - t1_list))


# --------------------------------------------------
# GENERATOR PERFORMANCE TEST ON CREATION
# --------------------------------------------------

# Start measuring execution time
t1_generator = time.perf_counter()

# Create a generator object
# IMPORTANT: People are NOT generated yet
people = people_generator(10_000_000)

# Stop measuring execution time
t2_generator = time.perf_counter()


# Display memory usage and execution time for the generator
print("\nGenerator on creation:")
print('Memory (After): {}Mb'.format(mem_profile.memory_usage_psutil()))
print('Took {} Seconds'.format(t2_generator - t1_generator))

# --------------------------------------------------
# GENERATOR PERFORMANCE TEST WITH GENERTION
# --------------------------------------------------

# Start measuring execution time
t1_generator = time.perf_counter()

# Create a generator object
# IMPORTANT: People are NOT generated yet
people = people_generator(10_000_000)

# Iterate through all generated people
for person in people:
    pass

# Stop measuring execution time
t2_generator = time.perf_counter()


# Display memory usage and execution time for the generator
print("\nGenerator with generation:")
print('Memory (After): {}Mb'.format(mem_profile.memory_usage_psutil()))
print('Took {} Seconds'.format(t2_generator - t1_generator))