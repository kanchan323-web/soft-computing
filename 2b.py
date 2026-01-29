#Practical 2b: Generate XOR Function using McCulloch-Pitts Neuron
import numpy as np

w11 = 1 
w12 = 1 
w21 = 1 
w22 = -1
v1 = 1 
v2 = -1 
theta = 1

x1 = np.array([0, 0, 1, 1]) 
x2 = np.array([0, 1, 0, 1]) 
z = np.array([0, 1, 1, 0])

con = 1
while con == 1:
    
    zin1 = x1 * w11 + x2 * w21 
    zin2 = x1 * w12 + x2 * w22

    y1 = [1 if zin >= theta else 0 for zin in zin1]
    y2 = [1 if zin >= theta else 0 for zin in zin2]

    yin = np.array(y1) * v1 + np.array(y2) * v2
    y = [1 if yi >= theta else 0 for yi in yin]

    print("Net Input to Output Layer (yin):", yin)
    print("XOR Output:", y)

    if np.array_equal(y, z):
        con = 0 
        print("Network successfully learned XOR function.")
    else:
        print("Network did not learn. Adjust weights.")
        break  
