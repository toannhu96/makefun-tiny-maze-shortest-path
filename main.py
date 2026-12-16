t=open(0).read().split();p=1
for _ in t[:int(t[0])]:
 R=int(t[p]);s='#'.join(t[p+2:p+2+R]);W=len(t[p+2])+1;p+=R+2;O={i for i,c in enumerate(s)if'#'!=c};f={s.find('S')}&O;d=0
 while f and s.find('E')not in f:O-=f;f={j for i in f for j in(i-1,i+1,i-W,i+W)}&O;d+=1
 print(d if f else-1)
