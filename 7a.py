#Practical 7a: Line Separation
import numpy as np
import matplotlib.pyplot as plt

def create_distance_function(a, b, c):
    def distance(x, y):
        nom = a * x + b * y + c
        pos = 1 if nom > 0 else -1 if nom < 0 else 0
        return np.abs(nom) / np.sqrt(a ** 2 + b ** 2), pos
    return distance

points = [(3.5, 1.8), (1.1, 3.9)]

fig, ax = plt.subplots()
ax.set_xlabel("Sweetness")
ax.set_ylabel("Sourness")
ax.set_xlim([-1, 6])
ax.set_ylim([-1, 8])

for i, (x, y) in enumerate(points):
    color = 'darkorange' if i == 0 else 'yellow'
    ax.plot(x, y, "o", color=color, markersize=10)

X = np.arange(-0.5, 5, 0.1)
for x in np.linspace(0, 1, num=10):
    slope = np.tan(np.arccos(x))
    dist_func = create_distance_function(slope, -1, 0)
    Y = slope * X

    results = [dist_func(*point) for point in points]
    if results[0][1] != results[1][1]:
        ax.plot(X, Y, "g-")
    else:
        ax.plot(X, Y, "r-")

plt.show()
