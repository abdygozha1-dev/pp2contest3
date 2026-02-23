def strtoint(num, s):
    list=['ZER', 'ONE', 'TWO', 'THR', 'FOU', 'FIV', 'SIX', 'SEV', 'EIG','NIN']
    s1=s[:3]
    for i in range(len(list)):
        if s1==list[i]:
            num+=str(i)
    s=s[3:]
    if len(s)!=0:
        return strtoint(num, s)
    else:
        return num
    
def inttostr(str_num):
    list=['ZER', 'ONE', 'TWO', 'THR', 'FOU', 'FIV', 'SIX', 'SEV', 'EIG','NIN']
    s=''
    for x in str_num:
        s+=list[int(x)]
    return s

line=input()
if '+' in line:
    num=''
    s1, s2 =line.split('+')
    num1=strtoint(num, s1)
    num2=strtoint(num, s2)
    sum=int(num1)+int(num2)
    print(inttostr(str(sum)))
elif '-' in line:
    num=''
    s1, s2=line.split('-')
    num1=strtoint(num, s1)
    num2=strtoint(num, s2)
    subtr=int(num1)-int(num2)
    print(inttostr(str(subtr)))
elif '*' in line:
    num=''
    s1, s2=line.split('*')
    num1=strtoint(num, s1)
    num2=strtoint(num, s2)
    mult=int(num1)*int(num2)
    print(inttostr(str(mult)))