from pentagon_six_lengths import palette
from pentagon_marks import candidates,prune
from collections import Counter
def gen(w=(),k=0):
    if k>5:return
    if len(w)==10:
        if palette['canonical'](w):yield w
        return
    for i in range(k+1):
        yield from gen(w+(i,),max(k,i+1))

def inputs():
    for w in gen():
        if palette['test'](w[:5],w[5:])!='open':continue
        if min(len(set(w[:5])),len(set(w[5:])))==5:continue
        if candidates(w) is None:continue
        yield w

if __name__=='__main__':
    c=Counter(); tot=Counter()
    for w in gen():
        q=max(w)+1
        tot[q]+=1
        stage=palette['test'](w[:5],w[5:])
        if stage!='open':c[q,stage]+=1;continue
        if min(len(set(w[:5])),len(set(w[5:])))==5:c[q,'d']+=1;continue
        t=candidates(w)
        if t==None:c[q,'un']+=1;continue
        if not prune(t):c[q,'prune']+=1;continue
        c[q,'in']+=1
    print(tot,c)
