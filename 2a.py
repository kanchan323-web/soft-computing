# Practical 2a: Implement AND/NOT Function using McCulloch-Pitts Neuron
num_ip = int(input("Enter the number of inputs: ")) 
w1 = 1  
w2 = -1 

x1 = [int(input("x1 = ")) for _ in range(num_ip)] 
x2 = [int(input("x2 = ")) for _ in range(num_ip)] 

Yin = [x1[i] * w1 + x2[i] * w2 for i in range(num_ip)] 

Y = [1 if yin >= 1 else 0 for yin in Yin]

print("Net Input (Yin) = ", Yin)
print("Output (Y) = ", Y)
