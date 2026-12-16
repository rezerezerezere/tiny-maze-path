import os
os.makedirs('/output',exist_ok=True)
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  t=open('/input/'+f).read().split();i=1;o=[]
  for _ in range(int(t[0])):
   R,C=int(t[i]),int(t[i+1]);g=t[i+2:i+2+R];i+=2+R
   s=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0]
   d={s:0};q=[s]
   for r,c in q:
    for x,y in((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
     if 0<=x<R and 0<=y<C and g[x][y]!='#'and(x,y)not in d:
      d[x,y]=d[r,c]+1;q+=[(x,y)]
   o+=[str(min([v for(r,c),v in d.items()if g[r][c]=='E']or[-1]))]
  open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
