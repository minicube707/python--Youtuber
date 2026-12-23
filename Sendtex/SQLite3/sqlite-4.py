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
#      Graph from database table example
# ================================================

conn = sqlite3.connect('tutorial.db')
c = conn.cursor()


def graph_data():
    c.execute('SELECT datestamp, value FROM stuffToPlot ORDER BY datestamp')
    data = c.fetchall()

    dates = []
    values = []

    for row in data:
        dates.append(parser.parse(row[0]))
        values.append(float(row[1]))

    plt.figure(figsize=(10, 5))
    plt.plot(dates, values, marker='o', linestyle='-')

    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.title('Data over time')

    plt.gcf().autofmt_xdate()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


graph_data()

c.close
conn.close()