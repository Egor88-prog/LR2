import math 
x=float(input())
y=float(input())
u=((8+((abs(x-y))**2)+1)**(1/3))/(x**2+y**2+2)-math.exp(abs(x-y))
print(u)