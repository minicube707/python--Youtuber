import sqlite3
import time
import datetime
import random

# ================================================
#      Read from (SELECT) Database table
# ================================================

conn = sqlite3.connect('tutorial.db')
c = conn.cursor()

def display_data(data):
    print("\nfetchall()")
    print(data)
    
    print("\nData:")
    for row in data:
        print(row)


def read_from_db():

    # --------------------------------------------------
    # 1. Read all records from the database
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("QUERY 1: Reading all records from stuffToPlot")
    print("=" * 60)

    c.execute('SELECT * FROM stuffToPlot')
    data = c.fetchall()

    print(f"Number of records retrieved: {len(data)}")
    print("Displaying all records...")
    display_data(data)


    # --------------------------------------------------
    # 2. Read records where value is equal to 3
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("QUERY 2: Filtering records where value = 3")
    print("=" * 60)

    c.execute('SELECT * FROM stuffToPlot WHERE value = 3')
    data = c.fetchall()

    print(f"Number of matching records: {len(data)}")
    print("Displaying filtered records...")
    display_data(data)


    # --------------------------------------------------
    # 3. Read records with a Unix timestamp above a threshold
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("QUERY 3: Filtering records where unix > 1798031007")
    print("=" * 60)

    c.execute('SELECT * FROM stuffToPlot WHERE unix > 1798031007')
    data = c.fetchall()

    print(f"Number of matching records: {len(data)}")
    print("Displaying records with a recent timestamp...")
    display_data(data)


    # --------------------------------------------------
    # 4. Read specific columns instead of all columns
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("QUERY 4: Selecting specific columns")
    print("Columns: keyword, unix, value, datestamp")
    print("Condition: unix > 1798031007")
    print("=" * 60)

    c.execute('''
        SELECT keyword, unix, value, datestamp
        FROM stuffToPlot
        WHERE unix > 1798031007
    ''')
    data = c.fetchall()

    print(f"Number of matching records: {len(data)}")
    print("Displaying selected columns...")
    display_data(data)


    # --------------------------------------------------
    # 5. Read only keyword and unix columns
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("QUERY 5: Selecting only keyword and unix")
    print("Condition: unix > 1798031007")
    print("=" * 60)

    c.execute('''
        SELECT keyword, unix
        FROM stuffToPlot
        WHERE unix > 1798031007
    ''')
    data = c.fetchall()

    print(f"Number of matching records: {len(data)}")
    print("Displaying keyword and timestamp only...")
    display_data(data)


    # --------------------------------------------------
    # End of database reading operations
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("Database reading operations completed successfully.")
    print("=" * 60)



read_from_db()

c.close
conn.close()