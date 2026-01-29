#Practical 6: Kohonen Self-Organizing Map (SOM)
from minisom import MiniSom
import matplotlib.pyplot as plt
import numpy as np

data = np.array([
    [0.80, 0.55, 0.22, 0.03],
    [0.82, 0.50, 0.23, 0.03],
    [0.80, 0.54, 0.22, 0.03],
    [0.80, 0.53, 0.26, 0.03],
    [0.79, 0.56, 0.22, 0.03],
    [0.75, 0.60, 0.25, 0.03],
    [0.77, 0.59, 0.22, 0.03]
])

som = MiniSom(x=6, y=6, input_len=4, sigma=0.3, learning_rate=0.5)

som.train_random(data, 100)

plt.imshow(som.distance_map().T, cmap='bone_r')  
plt.colorbar()

markers = ['o', 's', 'D', 'x', '^', 'v', '<']
colors = ['r', 'g', 'b', 'c', 'm', 'y', 'k']

for i, x in enumerate(data):
    w = som.winner(x)  
    plt.plot(w[0], w[1], markers[i % len(markers)], markerfacecolor='None',
             markeredgecolor=colors[i], markersize=12, markeredgewidth=2)

plt.show()
