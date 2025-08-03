"""
Program Name: Lab14
Author: Said Abdi
Purpose: plotting circle graph
Date: 07/27/2025
"""

import matplotlib.pyplot as plt
import math


x_values = []
y_values = []


for angle in range(360):
    radians = math.radians(angle)
    x = math.cos(radians)
    y = math.sin(radians)
    x_values.append(x)
    y_values.append(y)


plt.plot(x_values, y_values)

plt.grid(True)

plt.show()