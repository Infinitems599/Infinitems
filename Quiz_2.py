import math
a, b, c = input("请输入a,b,c边长，用空格分隔：").split()
a, b, c = float(a), float(b), float(c)
p = (a + b + c) / 2
try:
    s = math.sqrt(p * (p - a) * (p - b) * (p - c))
    print(f"三角形的面积是{s:.2e}")
except ValueError:
    print("输入的边长不能构成三角形")
