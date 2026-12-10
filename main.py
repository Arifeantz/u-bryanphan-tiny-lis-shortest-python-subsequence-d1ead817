import os
from bisect import*
D=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
f=os.listdir(D)[0]
a=map(int,open(D+'/'+f).read().split())
w=open(D[:-5]+'output/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 b=[]
 for _ in[0]*next(a):x=next(a);b[(j:=bisect_left(b,x)):j+1]=x,
 print(len(b),file=w)
