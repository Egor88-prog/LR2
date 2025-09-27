import math
cl_1=int(input("Учеников в 1 классе "))
cl_2=int(input("Учеников в 2 классе "))
cl_3=int(input("Учеников в 3 классе "))
p=int(math.ceil(cl_1/2)+math.ceil(cl_2/2)+math.ceil(cl_3/2))
print("Парт нужно ", p)