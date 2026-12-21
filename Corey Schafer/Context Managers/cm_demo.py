import os
from contextlib import contextmanager


# ==================================================
# 1. OPENING AND CLOSING A FILE MANUALLY
# ==================================================

print("\n" + "=" * 60)
print("1. OPENING AND CLOSING A FILE MANUALLY")
print("=" * 60)

# Open sample.txt in write mode ('w').
# If the file does not exist, Python creates it.
# If it already exists, its previous content is erased.
f = open('sample.txt', 'w')

# Write text into the file.
f.write('Lorem ipsum dolor sit amet, consectetur adipiscing elit.')

# Close the file manually.
# This is important to release system resources.
f.close()

# Check whether the file is closed.
print("Is the file closed?", f.closed)


# ==================================================
# 2. USING THE WITH STATEMENT
# ==================================================

print("\n" + "=" * 60)
print("2. OPENING A FILE WITH THE WITH STATEMENT")
print("=" * 60)

# The with statement automatically closes the file
# when the block of code is finished.
with open('sample.txt', 'w') as f:

    # Write text into the file.
    f.write('Lorem ipsum dolor sit amet, consectetur adipiscing elit.')

# The file is automatically closed here.
print("Is the file closed?", f.closed)


# ==================================================
# 3. CREATING A CONTEXT MANAGER USING A CLASS
# ==================================================

print("\n" + "=" * 60)
print("3. CUSTOM CONTEXT MANAGER USING A CLASS")
print("=" * 60)

# Create a custom context manager class.
class Open_File:

    # __init__() initializes the object.
    # It stores the filename and the opening mode.
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    # __enter__() is called when entering the with block.
    def __enter__(self):

        # Open the file using the specified filename and mode.
        self.file = open(self.filename, self.mode)

        # Return the opened file so it can be used as 'f'.
        return self.file

    # __exit__() is called when leaving the with block.
    # It receives information about any exception that occurred.
    def __exit__(self, exc_type, exc_val, traceback):

        # Close the file automatically.
        self.file.close()


# Use the custom context manager.
with Open_File('sample.txt', 'w') as f:

    # Write text into the file.
    f.write('Testing')

# Check whether the file has been closed.
print("Is the file closed?", f.closed)


# ==================================================
# 4. CREATING A CONTEXT MANAGER USING @contextmanager
# ==================================================

print("\n" + "=" * 60)
print("4. CONTEXT MANAGER USING @contextmanager")
print("=" * 60)

# The @contextmanager decorator allows us to create
# a context manager using a generator function.
@contextmanager
def open_file(file, mode):

    # Open the file.
    f = open(file, mode)

    # yield gives control to the with block.
    # The opened file is made available as 'f'.
    yield f

    # Once the with block finishes, execution continues here.
    # Close the file.
    f.close()


# Use the context manager.
with open_file('sample.txt', 'w') as f:

    # Write text into the file.
    f.write('Lorem ipsum dolor sit amet, consectetur adipiscing elit.')

# Check whether the file is closed.
print("Is the file closed?", f.closed)


# ==================================================
# 5. CHANGING THE CURRENT WORKING DIRECTORY
# ==================================================

print("\n" + "=" * 60)
print("5. CHANGING THE CURRENT WORKING DIRECTORY")
print("=" * 60)

# Save the current working directory, change to Sample-Dir-One,
# display its contents, and return to the original directory.
cwd = os.getcwd()
os.chdir('Sample-Dir-One')
print("\nContents of Sample-Dir-One:")
print(os.listdir())
os.chdir(cwd)


# Save the current working directory, change to Sample-Dir-Two,
# display its contents, and return to the original directory.
cwd = os.getcwd()
os.chdir('Sample-Dir-Two')
print("\nContents of Sample-Dir-Two:")
print(os.listdir())
os.chdir(cwd)


# ==================================================
# 6. CREATING A DIRECTORY CONTEXT MANAGER
# ==================================================

print("\n" + "=" * 60)
print("6. CHANGING DIRECTORIES USING @contextmanager")
print("=" * 60)

# Create a context manager that temporarily changes
# the current working directory.
@contextmanager
def change_dir(destination):

    # try/finally ensures that the original directory
    # is restored even if an exception occurs.
    try:

        # Save the current working directory.
        cwd = os.getcwd()

        # Change to the destination directory.
        os.chdir(destination)

        # Give control back to the with block.
        yield

    finally:

        # Restore the original working directory.
        os.chdir(cwd)


# Temporarily move to Sample-Dir-One.
with change_dir('Sample-Dir-One'):

    # Display the contents of the directory.
    print("\nContents of Sample-Dir-One:")
    print(os.listdir())

# The original working directory is restored here.


# Temporarily move to Sample-Dir-Two.
with change_dir('Sample-Dir-Two'):

    # Display the contents of the directory.
    print("\nContents of Sample-Dir-Two:")
    print(os.listdir())

# The original working directory is restored here.


# ==================================================
# END OF PROGRAM
# ==================================================

print("\n" + "=" * 60)
print("END OF PROGRAM")
print("=" * 60)
