from os import*;del open
I=getenv('MAKEFUN_INPUT_DIR','/input');O=getenv('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(I)[0];t=open(I+'/'+f).read().split()[1:];o=''
while t:
 R,C=map(int,t[:2]);w=C+1;g='#'*w+'#'.join(t[2:2+R])+'#'*w;t=t[2+R:];e,s=map(g.find,'ES');v=q={s};d=0
 while q and e not in v:
  d+=1;q={x for p in q for x in(p-1,p+1,p-w,p+w)if g[x]!='#'}-v;v|=q
 o+=f'{d*(e in v)or-1}\n'
open(O+'/'+f[:-2]+'out','w').write(o)
