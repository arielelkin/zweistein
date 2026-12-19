from cairo_dense import *
from cairo_ring import run,necklaces
from contextlib import redirect_stdout
import io
def carriers():
    for source in ('two-cross','remaining-eighteen'):
        for r in json.loads((root/f'partial-contact-cairo-{source}-residual-colors.json').read_text())['records']:
            if r['source_order_chamber_id'] or (source=='remaining-eighteen' and r['flat_id'] not in (142,239,459,575,759)):continue
            yield r['pattern'],r['flat_id'],matrix(K,r['arm_forms']+r['e_forms'])
def match(L):
    Y=matrix(K,L)
    for x,y,z in product((0,1),repeat=3):
        ii=[0,1,2,3];jj=[4,5,6,7]
        if x:ii.reverse()
        if y:jj.reverse()
        B=Y.matrix_from_rows((jj+ii+[9,8]) if z else (ii+jj+[8,9]))
        for p,k,X in targets:
            if X*B[:X.ncols()]==B:return (x,y,z,p,k)
targets=list(carriers())
def chambers(L):
    if len(L[0])==1:
        yield vector(K,[1]);return
    a=L[0]
    o=vector(K,[1/a[0],0] if a[0] else [0,1/a[1]])
    d=vector(K,[a[1],-a[0]])
    cuts=sorted({-(z*o)/(z*d) for z in L+[x-y for x,y in combinations(L[:8],2)] if z*d})
    assert cuts
    for t in [cuts[0]-1]+[(x+y)/2 for x,y in zip(cuts,cuts[1:])]+[cuts[-1]+1]:
        q=o+t*d
        if all(z*q>0 for z in L):yield q
def data_for(L,q):
    E=slots(L)
    options=[]
    for i in range(8):
        opts={(tuple(L[i]),)}
        for j in range(8):
            if L[j]*q<L[i]*q and any(t in E[i] for t in E[j]):
                v=tuple(L[i]-L[j])
                opts.add((v,tuple(L[j])) if i%2 else (tuple(L[j]),v))
        options.append(sorted(opts))
    for i in (8,9):
        opts={(tuple(L[i]),)}
        for j,k in product(range(8),repeat=2):
            if L[j^1]==L[k^1] and L[j]+L[k]==L[i]:opts.add((tuple(L[j]),tuple(L[k])))
        options.append(sorted(opts))
    vs=[]
    for s in range(2):
        for parts in product(*options[4*s:4*s+4],options[8+s]):
            atoms=[dict(angle_at_start=180 if j else a,length_form=list(map(str,t))) for a,v in zip((120,90,120,90,120),parts) for j,t in enumerate(v)]
            vs.append(dict(species=s,atoms=atoms))
    return dict(flat_id=0,variant_inventory=vs)
def inputs():
    for p,k,rows in json.loads((root/'cairo-dense.json').read_text()):
        L=[vector(K,t) for t in rows]
        m=match(L)
        if m:yield p,k,0,m,None,None;continue
        for cid,q in enumerate(chambers(L)):yield p,k,cid,None,L,q
if __name__=='__main__':
    count=Counter()
    results=[]
    for p,k,cid,m,L,q in inputs():
        if m:
            count[m[3:]]+=1
            results.append([p,k,m])
            continue
        data=data_for(L,q)
        n=len(data['variant_inventory'])
        if n>100:print('large',p,k,cid,n,flush=True)
        with redirect_stdout(io.StringIO()):obj=run(data)
        if not obj[0]:
            count['dead']+=1
            results.append([p,k,'dead',cid,list(map(str,q)),n])
            continue
        print(p,k,cid,n,len(obj[0]),flush=True)
        count['survive']+=1
    print(count)
    assert count['survive']==0
    (root/'cairo-dense-results.json').write_text(json.dumps(results,indent=2)+'\n')
