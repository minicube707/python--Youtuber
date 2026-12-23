import sqlite3

# ================================================
#    Creating a database, table, and inserting
# ================================================


# How SQL Databases Work

# 1. What is an SQL Database?
# An SQL database is a system used to store, organize, manage, and retrieve data efficiently using SQL (Structured Query Language),
# a language that allows users to interact with databases through commands such as SELECT, INSERT, UPDATE, and DELETE.

# 2. How is Data Organized?
# Data is generally organized into tables, which contain rows and columns, making it easier to structure information and perform queries.

# 3. What is the Difference Between SQLite and MySQL?
# SQLite and MySQL are two popular relational database management systems (RDBMS) that both use SQL, but they work differently.

# SQLite is a lightweight, serverless database that stores all its data in a single file and does not require any server configuration,
# user management, or complex setup. It is included in Python's standard library, making it very convenient for small applications,
# development, and prototyping.

# MySQL, on the other hand, is a client-server database system that requires a separate server to manage data and
# handle connections from multiple users simultaneously. This makes it more suitable for large applications, websites,
# and systems that require multiple users to access and modify data at the same time.

# 4. How are SQL Databases Different from Traditional Files?
# Unlike traditional text files, SQL databases allow users to search, modify, and retrieve specific data without having to read or
# rewrite the entire file, which makes data management more efficient.

# 5. Conclusion
# In short, SQLite is simple and lightweight, while MySQL is more powerful and designed for applications requiring scalability and concurrent access.


conn = sqlite3.connect('tutorial.db')
c = conn.cursor()


def create_table():
    c.execute("CREATE TABLE IF NOT EXISTS stuffToPlot(unix REAL, datestamp TEXT, keyword TEXT, value REAL)")


def data_entry():
    c.execute("INSERT INTO stuffToPlot VALUES(1452549219,'2016-01-11 13:53:39','Python',6)")

    conn.commit()
    c.close()
    conn.close()


create_table()
data_entry()