#Practical 8b: Membership and Identity Operators is, is not
x = 5
if type(x) is int:
    print(f"{x} is of type int")
else:
    print(f"{x} is not of type int")

y = 5.2
if type(y) is not int:
    print(f"{y} is not of type int, it is of type {type(y).__name__}")
else:
    print(f"{y} is of type int")
