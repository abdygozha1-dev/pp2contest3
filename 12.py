l=list(input().split())
if l[0]=='Manager':
    total=int(l[2])*(1+int(l[3])/100)
elif l[0]=='Developer':
    total=int(l[2])+500*int(l[3])
else:
    total=int(l[2])
print(f"Name: {l[1]}, Total: {total:.2f}")