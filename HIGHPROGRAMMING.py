# Simple use of Matplotlib

import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

# Create Line Graph
plt.plot(x, y, marker='o')

# Add Title and Labels
plt.title("Simple Line Graph")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

# Display Graph
plt.show()