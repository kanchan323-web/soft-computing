#Practical 3b: Implement Delta Rule

import numpy as np

x = np.array([float(input("Initial input {}: ".format(i+1))) for i in range(3)]) 
weights = np.array([float(input("Initial weight {}: ".format(i+1))) for i in range(3)]) 
desired = np.array([float(input("Desired output {}: ".format(i+1))) for i in range(3)]) 
learning_rate = float(input("Enter learning rate: "))

actual = x * weights
while not np.array_equal(desired, actual):
    for i in range(3):
        weights[i] += learning_rate * (desired[i] - actual[i]) 
    actual = x * weights
    print("Updated weights:", weights)
    print("Updated actual:", actual)

print("Final weights after learning:", weights)
