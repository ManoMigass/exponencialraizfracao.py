import math

a = int(input())
b = int(input())
x = float(input())
y = float(input())

resultado = a + (b ** x) - math.sqrt(b) + (a + b) / (x - y)
print(f"expressão: {resultado:.2f}")
