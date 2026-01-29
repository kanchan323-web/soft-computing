#Practical 5a: Write a Program for Hopfield Network
import numpy as np

class HopfieldNetwork:
    def __init__(self, size):
        self.size = size
        self.weights = np.zeros((size, size))
    
    def train(self, patterns):
        for pattern in patterns:
            self.weights += np.outer(pattern, pattern)
        np.fill_diagonal(self.weights, 0)  

    def recall(self, pattern, steps=10):
        for _ in range(steps):
            pattern = np.sign(np.dot(self.weights, pattern))
        return pattern

patterns = np.array([[1, -1, 1, -1], [-1, 1, -1, 1]])

hopfield_net = HopfieldNetwork(size=4)
hopfield_net.train(patterns)

noisy_pattern = np.array([1, -1, -1, -1])
output_pattern = hopfield_net.recall(noisy_pattern)

print("Recalled pattern:", output_pattern)
