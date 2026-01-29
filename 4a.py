#Practical 4a: Write a Program for Backpropagation Algorithmimport numpy as np
import math
import numpy as np

v1 = np.array([0.6, 0.3])  
v2 = np.array([-0.1, 0.4])  
w = np.array([-0.2, 0.4, 0.1])  
b1 = 0.3  
b2 = 0.5 
x1, x2 = 0, 1  
alpha = 0.25  
target_output = 1  

zin1 = b1 + x1 * v1[0] + x2 * v2[0]
zin2 = b2 + x1 * v1[1] + x2 * v2[1]

z1 = 1 / (1 + math.exp(-zin1))  
z2 = 1 / (1 + math.exp(-zin2))  

yin = w[0] + z1 * w[1] + z2 * w[2]
y = 1 / (1 + math.exp(-yin))  

error = target_output - y
fyin = y * (1 - y)  
dk = error * fyin  

dw1 = alpha * dk * z1
dw2 = alpha * dk * z2
dw0 = alpha * dk

w[1] += dw1
w[2] += dw2
w[0] += dw0

din1 = dk * w[1]
din2 = dk * w[2]

fzin1 = z1 * (1 - z1)  
d1 = din1 * fzin1

fzin2 = z2 * (1 - z2)  
d2 = din2 * fzin2

v1[0] += alpha * d1 * x1
v2[0] += alpha * d1 * x2
v1[1] += alpha * d2 * x1
v2[1] += alpha * d2 * x2

print("Updated weights between input and hidden layers:", v1, v2)
print("Updated weights between hidden and output layer:", w)

