#Practical 5b: Write a Program for Radial Basis Function (RBF)

import numpy as np
from scipy.linalg import pinv, norm
from matplotlib import pyplot as plt

class RBF:
    def __init__(self, input_dim, num_centers, output_dim):
        self.input_dim = input_dim
        self.output_dim = output_dim
        self.num_centers = num_centers
        self.centers = np.random.uniform(-1, 1, (num_centers, input_dim))
        self.beta = 8  
        self.W = np.random.randn(num_centers, output_dim)  

    def _basis_function(self, center, data_point):
        return np.exp(-self.beta * norm(center - data_point) ** 2)

    def _calculate_activation(self, X):
        G = np.zeros((X.shape[0], self.num_centers))
        for ci, center in enumerate(self.centers):
            for xi, x in enumerate(X):
                G[xi, ci] = self._basis_function(center, x)
        return G

    def train(self, X, Y):
        
        random_indices = np.random.permutation(X.shape[0])[:self.num_centers]
        self.centers = X[random_indices]
        G = self._calculate_activation(X)
        
        self.W = np.dot(pinv(G), Y)

    def test(self, X):
        G = self._calculate_activation(X)
        Y = np.dot(G, self.W)
        return Y

if __name__ == '__main__':
    n = 100
    x = np.linspace(-1, 1, n).reshape(n, 1)
    y = np.sin(3 * (x + 0.5) ** 3 - 1)

    rbf = RBF(input_dim=1, num_centers=10, output_dim=1)
    rbf.train(x, y)
    z = rbf.test(x)

    plt.figure(figsize=(12, 8))
    plt.plot(x, y, 'k-', label="True Function")
    plt.plot(x, z, 'r-', linewidth=2, label="RBF Approximation")
    plt.plot(rbf.centers, np.zeros(rbf.num_centers), 'gs', label="RBF Centers")
    plt.xlim(-1.2, 1.2)
    plt.legend()
    plt.show()
