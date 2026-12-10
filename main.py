import os;from bisect import*
s=os.listdir(a:='/input/')[0]
n=map(int,open(a+s).read().split())
w=open('/output/'+s[:-2]+'out','w')
for _ in' '*next(n):
 d=[]
 for _ in' '*next(n):j=bisect_left(d,x:=next(n));d[j:j+1]=x,
 print(len(d),file=w)