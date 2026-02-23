l=list(map(int, input(). split()))
a=[]
for x in l:
    cnt=0
    for i in range(1, x+1):
        if x%i==0: cnt+=1
    if cnt==2:
        a.append(x)
if len(a)!=0:
    for x in a:
        print(x, end=' ')
else:
    print("No primes")