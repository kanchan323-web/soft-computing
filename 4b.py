#Practical 4b: Error Backpropagation Algorithm (EBPA)
import math

a0 = -1 
t = -1 
w10 = float(input("Enter weight for first network: ")) 
b10 = float(input("Enter bias for first network: ")) 
w20 = float(input("Enter weight for second network: ")) 
b20 = float(input("Enter bias for second network: ")) 
c = float(input("Enter learning coefficient: ")) 

n1 = w10 * a0 + b10
a1 = math.tanh(n1)

n2 = w20 * a1 + b20
a2 = math.tanh(n2)

e = t - a2
s2 = -2 * (1 - a2 * a2) * e
s1 = (1 - a1 * a1) * w20 * s2

w21 = w20 - (c * s2 * a1)
w11 = w10 - (c * s1 * a0)
b21 = b20 - (c * s2)
b11 = b10 - (c * s1)

print("Updated weight of first network w11 =", w11)
print("Updated weight of second network w21= ", w21)
print("Updated bias of first network b10 =", b11)
print("Updated bias of second network b20 =", b21)
