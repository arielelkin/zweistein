from cairo_links import *
from cairo_ring_sep import solve
for file in sorted(Path('research/certificates').glob('partial-contact-cairo-first-corona-*.json')):
    data=json.loads(file.read_text())
    fid=data['flat_id']
    if fid in (459,906):continue
    obj=run(data)
    if fid in (46,49):rings,links=solve(obj)
    else:links=quotient(obj);rings=necklaces(obj)
    numbers=sorted(set(i for i,x,j,y in links))
    records=[]
    for i in numbers:
        f,r=rings[i]
        v=obj[-1][f[0]]
        rec=data['variant_inventory'][v]
        h=obj[0].index(list(f))%2
        w=rec['atoms']
        mates={x:(numbers.index(j),rings[j][0].index(y)) for k,x,j,y in links if i==k}
        records.append(dict(kind=rec['species'],reflected=h,
            angles=[obj[1][x] for x in f],
            lengths=[w[(-2-j)%len(w) if h else j]['length_form'] for j in range(len(w))],
            mates=[mates[x] for x in f]))
    Path(f'research/certificates/cairo-ring-{fid}.json').write_text(json.dumps(records,indent=2)+'\n')
