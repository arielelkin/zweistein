from cairo_ring import *
def refine(obj):
    F,A,N,P,M,labels=obj
    rings=necklaces(obj)
    while True:
        valid=set()
        for f,r in rings:
            b=dict(zip(f,r))
            for x,y in b.items():
                v=N[b[x]]
                # at x, neighboring sectors b[P[x]] and N[b[x]]
                t=b[P[x]];u=N[b[N[x]]]
                if A[x]+A[t]+A[v]==270:t=None
                if A[N[x]]+A[y]+A[u]==270:u=None
                valid.add((x,y,t,u))
        def ok(f,r):
            b=dict(zip(f,r))
            for x,y in b.items():
                t=b[P[x]];u=N[b[N[x]]]
                if A[x]+A[t]+A[N[y]]==270:t=None
                if A[N[x]]+A[y]+A[u]==270:u=None
                if (y,x,u,t) not in valid:return False
            return True
        new=[(f,r) for f,r in rings if ok(f,r)]
        print('count',len(rings),len(valid),len(new))
        if len(new)==len(rings):return rings
        rings=new
if __name__=='__main__':
    for file in sorted(Path('research/certificates').glob('partial-contact-cairo-first-corona-separated*.json')):
        obj=run(json.loads(file.read_text()))
        refine(obj)
