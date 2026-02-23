import math
x1, y1=map(int, input().split())
x2, y2=map(int, input().split())
x3, y3=map(int, input().split())
dist=math.sqrt((x3-x2)**2+(y3-y2)**2)
print(f"({x1}, {y1})")
print(f"({x2}, {y2})")
print(f"{dist:.2f}")