#Practical 1b: Binary and Bipolar Sigmoidal Function Output

import math

n = int(input("Enter number of elements : "))  
inputs = [float(input(f"Enter input {i+1}: ")) for i in range(n)]  
weights = [float(input(f"Enter weight {i+1}: ")) for i in range(n)]  
bias = float(input("Enter bias: "))

Yin = sum(inputs[i] * weights[i] for i in range(n)) + bias  

def binary_sigmoid(yin):
    return 1 / (1 + math.exp(-yin))

def bipolar_sigmoid(yin):
    return (2 / (1 + math.exp(-yin))) - 1

print("Net input (Yin):", round(Yin, 3))
print("Binary Sigmoid Output:", round(binary_sigmoid(Yin), 3))
print("Bipolar Sigmoid Output:", round(bipolar_sigmoid(Yin), 3))
