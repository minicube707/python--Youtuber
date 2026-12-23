import sqlite3
import time
import datetime
import random

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from dateutil import parser
from matplotlib import style
style.use('fivethirtyeight')

# ================================================
#             UPDATE and DELETE
# ================================================

conn = sqlite3.connect('tutorial.db')
c = conn.cursor()


def del_and_update():
    c.execute('SELECT * FROM stuffToPlot')
    data = c.fetchall()
    print('\n' + 30 * '=')
    [print(row) for row in data]

    c.execute('UPDATE stuffToPlot SET value = 99 WHERE value = 3')
    conn.commit()

    c.execute('SELECT * FROM stuffToPlot')
    data = c.fetchall()
    print('\n' + 30 * '=')
    [print(row) for row in data]

    c.execute('DELETE FROM stuffToPlot WHERE value = 99')
    conn.commit()

    c.execute('SELECT * FROM stuffToPlot')
    data = c.fetchall()
    print('\n' + 30 * '=')
    [print(row) for row in data]


del_and_update()

c.close
conn.close()