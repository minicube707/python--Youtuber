import sqlite3
from employee import Employee

# ==========================================
# SQL (Structured Query Language) is a programming language used to communicate with relational databases.
# It allows users to create tables, insert data, retrieve information, update existing records, and delete data.
# SQL is commonly used to manage and organize large amounts of data efficiently.
# It works with database management systems such as SQLite, MySQL, PostgreSQL, and Microsoft SQL Server.
# For example, SQL uses commands like SELECT to retrieve data, INSERT to add new records, UPDATE to modify data, and DELETE to remove records.
# In Python, we can use the sqlite3 module to interact with SQLite databases and execute SQL queries directly from our code.
# ==========================================

# ==========================================
# 1. DATABASE CONNECTION
# ==========================================

# Connect to an in-memory SQLite database
# Data is stored temporarily in RAM and disappears when the connection is closed
conn = sqlite3.connect(':memory:')

# To create or connect to a real SQLite database file instead,
# use the following line:
# conn = sqlite3.connect('employee.db')

# If the file does not exist, SQLite will automatically create it.
# The database will be saved on your computer and data will persist after closing the connection.


# Create a cursor to execute SQL commands
c = conn.cursor()

print("Database connection established successfully!")


# ==========================================
# 2. CREATE TABLE
# ==========================================

# Create the employees table if it does not exist
c.execute("""
    CREATE TABLE employees (
        first TEXT,
        last TEXT,
        pay INTEGER
    )
""")

print("Employees table created successfully!")


# ==========================================
# 3. INSERT INITIAL DATA
# ==========================================

# Insert employees directly using SQL
c.execute("INSERT INTO employees VALUES (?, ?, ?)", ('Corey', 'Schafer', 50000))
c.execute("INSERT INTO employees VALUES (?, ?, ?)", ('Mary', 'Schafer', 70000))
conn.commit()

print("Initial employees inserted successfully!")


# ==========================================
# 4. CREATE EMPLOYEE OBJECTS
# ==========================================

# Create Employee instances
emp_1 = Employee('John', 'Doe', 80000)
emp_2 = Employee('Jane', 'Doe', 90000)

# Display employee attributes
print("\n--- Employee Information ---")

print(f"Employee 1: {emp_1.first} {emp_1.last}")
print(f"Salary: {emp_1.pay}")

print(f"\nEmployee 2: {emp_2.first} {emp_2.last}")
print(f"Salary: {emp_2.pay}")


# ==========================================
# 5. INSERT DATA USING EMPLOYEE OBJECTS
# ==========================================

# It is better to use parameterized queries (? or :name) instead of f-strings or string concatenation when executing SQL queries.
# This helps prevent SQL Injection attacks by ensuring that user input is treated as data rather than executable SQL code.
# It is a security best practice when working with databases.

# Insert an employee using positional placeholders (?)
c.execute("INSERT INTO employees VALUES (?, ?, ?)", (emp_1.first, emp_1.last, emp_1.pay))

# Insert another employee using named placeholders (:name)
c.execute(
    """
    INSERT INTO employees VALUES (:first, :last, :pay)
    """,
    {
        'first': emp_2.first,
        'last': emp_2.last,
        'pay': emp_2.pay
    }
)

conn.commit()

print("\nBoth employee objects have been inserted!")


# ==========================================
# 6. SELECT DATA
# ==========================================

print("\n--- SELECT Examples ---")

# Select all employees with the last name Schafer
c.execute("SELECT * FROM employees WHERE last = ?",('Schafer',))

print("Employees with last name Schafer:")
print(c.fetchall())


# Select all employees with the last name Doe
c.execute("SELECT * FROM employees WHERE last = :last", {'last': 'Doe'})

print("\nEmployees with last name Doe:")
print(c.fetchall())


# ==========================================
# 7. FETCH METHODS
# ==========================================

# Fetch Methods in SQLite:
# - fetchone(): Retrieves the next single row from the query results.
# - fetchmany(n): Retrieves the next n rows (5 by default).
# - fetchall(): Retrieves all remaining rows from the query results.

# IMPORTANT:
# The cursor moves forward each time we fetch data.
# Already retrieved rows are not returned again.
# To retrieve the same data again, execute the SQL query again.

print("\n--- FETCH Methods ---")

# Execute a SELECT query
c.execute("SELECT * FROM employees")

# Fetch only the first row
print("First employee:")
print(c.fetchone())

# Fetch the next two rows
print("\nNext two employees:")
print(c.fetchmany(2))

# Fetch all remaining rows
print("\nRemaining employees:")
print(c.fetchall())


# ==========================================
# 8. DATABASE FUNCTIONS
# ==========================================

def insert_emp(emp):
    """Insert an employee into the database."""

    with conn:
        c.execute(
            """
            INSERT INTO employees VALUES (:first, :last, :pay)
            """,
            {
                'first': emp.first,
                'last': emp.last,
                'pay': emp.pay
            }
        )

    print(f"Employee {emp.first} {emp.last} inserted successfully!")


def get_emps_by_name(lastname):
    """Retrieve employees matching a specific last name."""

    c.execute("SELECT * FROM employees WHERE last = :last", {'last': lastname})
    return c.fetchall()


def update_pay(emp, pay):
    """Update an employee's salary."""

    with conn:
        c.execute(
            """
            UPDATE employees
            SET pay = :pay
            WHERE first = :first AND last = :last
            """,
            {
                'first': emp.first,
                'last': emp.last,
                'pay': pay
            }
        )

    print(f"Salary updated for {emp.first} {emp.last}: {pay}")


def remove_emp(emp):
    """Delete an employee from the database."""

    with conn:
        c.execute(
            """
            DELETE FROM employees
            WHERE first = :first AND last = :last
            """,
            {
                'first': emp.first,
                'last': emp.last
            }
        )

    print(f"Employee {emp.first} {emp.last} removed successfully!")


# ==========================================
# 9. TEST DATABASE FUNCTIONS
# ==========================================

print("\n--- TEST DATABASE FUNCTIONS ---")

# Insert employees using the insert function
insert_emp(emp_1)
insert_emp(emp_2)

# Retrieve employees with the last name Doe
emps = get_emps_by_name('Doe')

print("\nEmployees with last name Doe:")
print(emps)


# Update Jane Doe's salary
update_pay(emp_2, 95000)

# Remove John Doe from the database
remove_emp(emp_1)


# Retrieve employees again to check the changes
emps = get_emps_by_name('Doe')

print("\nEmployees after update and deletion:")
print(emps)


# ==========================================
# 10. CLOSE DATABASE CONNECTION
# ==========================================

# Close the database connection
conn.close()

print("\nDatabase connection closed successfully!")
