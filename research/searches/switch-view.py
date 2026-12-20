import ast,sys
def show(R,y='x'):
 n=len(R[0][1])-1
 m=dict(R)
 def val(i):
  if i not in m:return str(y+str(i))
  p=m[i]
  return ('('+str(p[-1])+''.join(f'{-v:+d}'+y+str(j) for j,v in enumerate(p[:-1]) if v and j!=i)+')/'+str(p[i])) if p[i]!=1 else str(p[-1])+''.join(f'{-v:+d}'+y+str(j) for j,v in enumerate(p[:-1]) if v and j!=i)
 return ' '.join(val(i) for i in range(n))
def rows(path):
 for l in open(path):
    if not l[0].isdigit():continue
    i=int(l.split()[0]);a,b,c,d,e,f=ast.literal_eval(l.split(' ',1)[1].replace(') (','),(').replace(') {','),{').replace('} (','},('))
    yield i,a,b,c,d,e,f
if __name__=='__main__':
 prev=-1
 for i,a,b,c,d,e,f in rows(sys.argv[1]):
    if i!=prev:prev=i;print(i,a,b,c)
    print(show(e,"a"),"//",show(f,"l"))
