# Practical 8a:Python program to find common members between two lists using 'in' operator

def overlapping(list1, list2):
    for i in list1:
        if i in list2:  
            return True
    return False

list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9]

if overlapping(list1, list2):
    print("Overlapping")
else:
    print("Not overlapping")
