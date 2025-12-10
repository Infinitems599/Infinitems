import math

r = eval(input("输入圆半径(米)："))
s = math.pi * r ** 2
print("圆面积为：{:.2e}平方米".format(s))