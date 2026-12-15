import glob
L=open(f:=glob.glob('/input/*')[0]).read().split()
o=open('/output'+f[6:-2]+'out','w');i=1
while L[i:]:
 r,c=map(int,L[i:i+2]);i+=2;g='#'.join(L[i:i+r])+'#'*-~c;i+=r
 v=q={g.find('S')};d=0
 while q and g.find('E')not in v:q={n for x in q for n in(x-1,x+1,x-~c,x+~c)if n not in v and g[n]>'#'};v|=q;d+=1
 print(d*(g.find('E')in v)or-1,file=o)
