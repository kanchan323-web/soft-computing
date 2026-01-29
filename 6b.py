import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

class ART1:
    def __init__(self, input_size, num_clusters, vigilance=0.75):
        self.input_size = input_size
        self.num_clusters = num_clusters
        self.vigilance = vigilance
        self.weights = np.ones((num_clusters, input_size))
        self.cluster_assignments = []
        
    def train(self, inputs):
        for input_pattern in inputs:
            cluster = self._learn_pattern(input_pattern)
            self.cluster_assignments.append(cluster)
    
    def _learn_pattern(self, input_pattern):
        input_pattern = np.array(input_pattern)
        while True:
            similarities = np.sum(np.minimum(self.weights, input_pattern), axis=1)
            norms = np.sum(self.weights, axis=1)
            activations = similarities / norms
            J = np.argmax(activations)
            if self._test_resonance(J, input_pattern):
                self.weights[J] = np.minimum(self.weights[J], input_pattern)
                return J
            activations[J] = -1
    
    def _test_resonance(self, J, input_pattern):
        intersection = np.sum(np.minimum(self.weights[J], input_pattern))
        input_norm = np.sum(input_pattern)
        return (intersection / input_norm) >= self.vigilance
    
    def predict(self, input_pattern):
        input_pattern = np.array(input_pattern)
        similarities = np.sum(np.minimum(self.weights, input_pattern), axis=1)
        norms = np.sum(self.weights, axis=1)
        activations = similarities / norms
        return np.argmax(activations)

def visualize_clusters(input_patterns, cluster_assignments, num_clusters):
    pca = PCA(n_components=2)
    reduced_data = pca.fit_transform(input_patterns)
    colors = ['r', 'g', 'b', 'c', 'm', 'y', 'k']
    plt.figure(figsize=(8, 6))
    for cluster_id in range(num_clusters):
        points = reduced_data[np.array(cluster_assignments) == cluster_id]
        plt.scatter(points[:, 0], points[:, 1], color=colors[cluster_id % len(colors)], label=f'Cluster {cluster_id+1}')
    plt.title('ART1 Clustering Visualization')
    plt.xlabel('Principal Component 1')
    plt.ylabel('Principal Component 2')
    plt.legend()
    plt.grid(True)
    plt.show()

input_patterns = [
    [1, 0, 1, 0, 1],
    [1, 1, 1, 0, 0],
    [0, 1, 0, 1, 0],
    [1, 0, 1, 0, 0],
    [0, 0, 0, 1, 1],
    [1, 1, 0, 0, 1],
    [0, 1, 0, 1, 1],
    [1, 0, 0, 1, 0],
]

art1 = ART1(input_size=5, num_clusters=3, vigilance=0.75)
art1.train(input_patterns)
visualize_clusters(input_patterns, art1.cluster_assignments, num_clusters=3)
