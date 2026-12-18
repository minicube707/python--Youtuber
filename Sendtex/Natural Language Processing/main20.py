import time

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib import style

# ========================================
# LIVE TWITTER SENTIMENT
# ========================================


# Set the chart style
style.use("ggplot")

fig = plt.figure()
ax1 = fig.add_subplot(1,1,1)


# Update the graph with the latest sentiment predictions
def animate(i):
    pullData = open("twitter-out.txt","r").read()
    lines = pullData.split('\n')

    xar = []
    yar = []

    x = 0
    y = 0

    # Calculate the cumulative sentiment score
    for l in lines[-500:]:
        x += 1
        if "pos" in l:
            y += 1
        elif "neg" in l:
            y -= 1

        xar.append(x)
        yar.append(y)
        
    # Refresh the graph
    ax1.clear()
    ax1.plot(xar,yar)


# Automatically update the graph every second
ani = animation.FuncAnimation(fig, animate, interval=1000)
plt.show()
