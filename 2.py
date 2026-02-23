def isUsual (num):
    b=True
    while b:
        if num%2==0:
            num//=2
        elif num%3==0:
            num//=3
        elif num%5==0:
            num//=5
        else:
            b=False
    if num==1:
        return True
    else:
        return False
    
num=int(input())  
if isUsual(num):
    print("Yes")  
else:
    print("No")