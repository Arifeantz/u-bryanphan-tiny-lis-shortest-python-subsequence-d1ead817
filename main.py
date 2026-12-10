import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 b=[]
 for _ in[0]*next(a):x=next(a);b[(j:=bisect_left(b,x)):j+1]=x,
 print(len(b),file=w)
