def valid(n):
    s=str(n)
    cnt=0
    for i in s:
        if int(i)%2==0:
            cnt+=1
    if cnt==len(s):
        return "Valid"
    else:
        return "Not valid"

n=int(input())
print(valid(n))