import numpy as np
import matplotlib.pyplot as plt

class HopfieldNetwork:
    def __init__(self, size):
        self.size = size
        self.weights = np.zeros((size, size))

    def train(self, patterns):
        """ Train the Hopfield network using Hebbian learning """
        for pattern in patterns:
            self.weights += np.outer(pattern, pattern)
        self.weights[np.diag_indices(self.size)] = 0  
    def predict(self, pattern, steps=5):
        """ Predict the pattern by updating asynchronously """
        for _ in range(steps):
            for i in range(self.size):
                net_input = np.dot(self.weights[i], pattern)
                pattern[i] = 1 if net_input >= 0 else -1
        return pattern

def create_checkerboard(size):
    pattern = np.indices((size, size)).sum(axis=0) % 2
    pattern = pattern.flatten()
    return np.where(pattern == 0, -1, 1)

def create_random_pattern(size, prob=0.5):
    return np.where(np.random.rand(size) < prob, 1, -1)

def plot_patterns(patterns, title="Patterns"):
    
    fig, axes = plt.subplots(1, len(patterns), figsize=(len(patterns) * 2, 2))
    
    if len(patterns) == 1:
        axes = [axes]  
    
    for i, pattern in enumerate(patterns):
        axes[i].imshow(pattern.reshape((pattern_size, pattern_size)), cmap='gray')
        axes[i].axis('off')
    
    plt.suptitle(title)
    plt.show()

pattern_size = 5
nr_neurons = pattern_size ** 2

hopfield_net = HopfieldNetwork(nr_neurons)

checkerboard = create_checkerboard(pattern_size)
random_patterns = [create_random_pattern(nr_neurons) for _ in range(3)]

hopfield_net.train([checkerboard] + random_patterns)

plot_patterns([checkerboard] + random_patterns, title="Stored Patterns")

noisy_checkerboard = checkerboard.copy()
flips = np.random.choice(np.arange(nr_neurons), size=4, replace=False)
noisy_checkerboard[flips] *= -1

plot_patterns([noisy_checkerboard], title="Noisy Checkerboard Pattern")
recovered_pattern = hopfield_net.predict(noisy_checkerboard.copy(), steps=4)

plot_patterns([recovered_pattern], title="Recovered Pattern After Network Dynamics")
