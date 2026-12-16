from collections import deque
t=open(0).read().split();p=1
for _ in range(int(t[0])):
 R,C=int(t[p]),int(t[p+1]);g=t[p+2:p+2+R];p+=R+2;s=''.join(g)
 a,e=s.find('S'),s.find('E');d={a:0};q=deque([a]);r=-1
 if a<0 or e<0:q=[]
 while q:
  k=q.popleft()
  if k==e:r=d[k];break
  i,j=divmod(k,C)
  for x,y in(i+1,j),(i-1,j),(i,j+1),(i,j-1):
   n=x*C+y
   if 0<=x<R and 0<=y<C and s[n]!='#'and n not in d:d[n]=d[k]+1;q.append(n)
 print(r)
