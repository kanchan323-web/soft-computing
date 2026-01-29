#Practical 3a: Implement Hebb's Rule
import numpy as np

x1 = np.array([1, 1, 1, -1, 1, -1, 1, 1, 1]) 
x2 = np.array([1, 1, 1, 1, -1, 1, 1, 1, 1])
y = np.array([1, -1])

weights = np.zeros((9,))
bias = 0

for i in range(9): 
    weights[i] += x1[i] * y[0] 
bias += y[0]

print("After learning first pattern:")
print("Weights:", weights)
print("Bias:", bias)


for i in range(9):
    weights[i] += x2[i] * y[1] 
bias += y[1]

print("After learning second pattern:")
print("Weights:", weights)
print("Bias:", bias)
