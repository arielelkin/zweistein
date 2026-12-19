"""Independent native metric and lattice-packing checks for Cairo ring witnesses."""
import json
import math
from itertools import product, permutations, combinations
from pathlib import Path
from sage.all import AA, QuadraticField, ZZ, ceil, floor, matrix, vector

K = QuadraticField(3, "w", embedding=AA(3).sqrt())
w = K.gen()
certs = Path("research/certificates")
def read(path):
    return json.loads(path.read_text())

def native(orbit, flat):
    tag = f"orbit{orbit}" if orbit is not None else "separated"
    record = read(certs / f"partial-contact-cairo-first-corona-{tag}-flat{flat}.json")
    arms = record["native_arm_forms"]
    ends = record["native_fifth_forms"]
    return [arms[4*i:4*i+4] + [ends[i]] for i in range(2)]

def det(p, q):
    return p[0]*q[1] - p[1]*q[0]

def close(p, q):
    return max(abs(float(a)-float(b)) for a,b in zip(p,q)) < 1e-10

def verify(flat, orbit, parameter, drawing):
    data = read(certs / f"cairo-ring-{flat}.json")
    words = native(orbit, flat)
    point = [1] if parameter is None else [1, parameter]
    def length(form):
        assert len(form) == len(point)
        return sum(K(s)*t for s,t in zip(form,point))
    if flat == 239 and parameter == (21*w+16)/97:
        assert [[length(f) for f in word] for word in words] == [
            [K(f[0]) for f in word] for word in native(6,906)]
    return verify_geometry(data,words,point,drawing,flat)

def verify_geometry(data,words,point,drawing,flat):
    def length(form):
        assert len(form) == len(point)
        return sum(K(s)*t for s,t in zip(form,point))
    directions = [vector(K, [1,0]), vector(K, [w/2,K(1)/2]), vector(K, [K(1)/2,w/2])]
    for _ in range(3):
        directions.extend(vector(K, [-y,x]) for x,y in directions[-3:])
    polygons = []
    headings = []
    corners = []
    for face in data:
        angles = face["angles"]
        ls = [length(f) for f in face["lengths"]]
        ids = [i for i,a in enumerate(angles) if a != 180]
        assert [angles[i] for i in ids] == [120,90,120,90,120] and all(x>0 for x in ls)
        sides = [sum(ls[i:j]) for i,j in zip(ids,ids[1:]+[len(ls)])]
        sides[-1] += sum(ls[:ids[0]])
        word = [length(f) for f in words[face["kind"]]]
        assert sides == word or sides == word[3::-1]+word[4:], (flat, sides, word)
        h = [0]
        for a in angles[1:]:
            h.append(h[-1] + (180-a)//30)
        positions = [vector(K,[0,0])]
        for j,s in enumerate(ls):
            positions.append(positions[-1] + s*directions[h[j] % 12])
        assert positions[-1] == positions[0]
        polygons.append(positions[:-1])
        headings.append(h)
        corners.append(ids)
    def rotate(p, h):
        c,s = directions[h % 12]
        x,y = p
        return vector(K,[c*x-s*y,s*x+c*y])
    poses = {(0,0): vector(K,[0,0])}
    pending = [(0,0)]
    faces = []
    kinds = []
    periods = []
    for i,angle in pending:
        t = poses[i,angle]
        poly = [t+rotate(p,angle) for p in polygons[i]]
        faces.append([poly[k] for k in corners[i]])
        kinds.append(data[i]["kind"])
        for k,(j,l) in enumerate(data[i]["mates"]):
            assert data[j]["mates"][l] == [i,k]
            new_angle = (angle+headings[i][k]+6-headings[j][l])%12
            a = poly[(k+1)%len(poly)] - rotate(polygons[j][l],new_angle)
            assert a+rotate(polygons[j][(l+1)%len(polygons[j])],new_angle) == poly[k]
            if (j,new_angle) in poses:
                periods.append(tuple(a-poses[j,new_angle]))
            else:
                poses[j,new_angle] = a
                pending.append((j,new_angle))
    assert {i for i,h in poses} == set(range(len(data)))
    assert set(kinds) == {0,1}
    unique_periods = [vector(K,p) for p in sorted(set(periods))]
    area = sum(det(p,q) for face in faces for p,q in zip(face,face[1:]+face[:1]))/2
    for u,v in permutations(unique_periods,2):
        if det(u,v) == area:
            inverse = matrix(K,[u,v]).inverse()
            if all(all(a in ZZ for a in p*inverse) for p in unique_periods):
                break
    else:
        raise AssertionError("lattice not recovered")
    if drawing:
        u,v = [sum(round(float(t))*h for t,h in zip(vector(K,p)*inverse,(u,v)))
               for p in drawing["basis"]]
        assert close(u,drawing["basis"][0]) and close(v,drawing["basis"][1])
        assert det(u,v) == area
        inverse = matrix(K,[u,v]).inverse()
        assert kinds == drawing["kinds"]
        assert len(faces) == len(drawing["faces"])
        assert all(len(f)==len(g) and all(close(p,q) for p,q in zip(f,g))
                   for f,g in zip(faces,drawing["faces"]))
    lattice_polygons = [[p*inverse for p in face] for face in faces]
    bounds = [[(min(p[k] for p in face),max(p[k] for p in face)) for k in (0,1)]
              for face in lattice_polygons]
    def touches_or_separates(a,b):
        for face in (a,b):
            for q,p in zip(face,face[1:]+face[:1]):
                axis = p-q
                lhs = [det(axis,x) for x in a]
                rhs = [det(axis,x) for x in b]
                if max(lhs)<=min(rhs) or max(rhs)<=min(lhs):
                    return True
        return False
    for i,a in enumerate(lattice_polygons):
        for j in range(i,len(lattice_polygons)):
            b = lattice_polygons[j]
            shifts = [range(int(ceil(AA(x-Y))),int(floor(AA(X-y)))+1)
                      for (x,X),(y,Y) in zip(bounds[i],bounds[j])]
            for ij in product(*shifts):
                if i != j or ij != (0,0):
                    assert touches_or_separates(a,[p+vector(K,ij) for p in b])
    print(flat,len(faces),kinds.count(0), tuple(u),tuple(v))
    return [[list(map(float,p)) for p in f] for f in faces]

def shape(face):
    edges = [(x-a,y-b) for (a,b),(x,y) in zip(face,face[1:]+face[:1])]
    lengths = [math.hypot(*p) for p in edges]
    scale = max(lengths)
    s = [x/scale for x in lengths]
    return [s[i:]+s[:i] for i in range(len(s))] + [
        s[::-1][i:]+s[::-1][:i] for i in range(len(s))]

def verify_families():
    intervals = {239:(w/4,w/3),46:(w/3,w),49:(0,w)}
    ray906 = (21*w+16)/97
    assert w/4 < ray906 < w/3
    for flat,(left,right) in intervals.items():
        data = read(certs / f"cairo-ring-{flat}.json")
        words = native(6 if flat == 239 else None,flat)
        angles = {}
        mates = {}
        following = {}
        forms = {}
        for i,face in enumerate(data):
            size = len(face["angles"])
            assert size == len(face["lengths"]) == len(face["mates"])
            word = [vector(K,f) for f in words[face["kind"]]]
            ring = [vector(K,f) for f in face["lengths"]]
            ids = [j for j,a in enumerate(face["angles"]) if a != 180]
            assert [face["angles"][j] for j in ids] == [120,90,120,90,120]
            ordered = ring[ids[0]:]+ring[:ids[0]]
            starts = [k-ids[0] for k in ids]+[size]
            sides = [sum(ordered[a:b]) for a,b in zip(starts,starts[1:])]
            assert sides in (word,word[3::-1]+word[4:])
            a,b,c,d,e = word
            assert b-c == w*(d-a) and e == w*c+d-2*a
            for j,(f,angle,mate) in enumerate(zip(ring,face["angles"],face["mates"])):
                assert f != 0 and min(f*vector(K,[1,t]) for t in (left,right)) >= 0
                angles[i,j] = angle
                mates[i,j] = tuple(mate)
                forms[i,j] = f
                following[i,j] = (i,(j+1)%size)
        for dart,mate in mates.items():
            assert mates[mate] == dart and forms[dart] == forms[mate]
            head = dart
            total = 0
            while total < 360:
                total += angles[head]
                head = following[mates[head]]
            assert head == dart and total == 360
    words46 = native(None,46)
    words49 = native(None,49)
    for first,second in zip(words46,words49[::-1]):
        for a,b in zip(first,second):
            s,t = map(K,b)
            assert list(map(K,a)) == [s+3*w*t,-2*t]
    # Positivity of P_d, Q_b (46) and P_b, Q_d (49) bounds the domains.
    assert list(map(K,words46[0][3])) == [-K(1)/2,w/2]
    assert list(map(K,words46[1][1])) == [3*w,-2]
    assert list(map(K,words49[0][1])) == [0,1]
    assert list(map(K,words49[1][3])) == [K(7)/4,-w/4]
    # At the two certificates’ common seam the first tile repeats an arm.
    for words in (words46,words49):
        a,b = map(K,words[0][1])
        c,d = map(K,words[0][2])
        assert a+b*w == c+d*w

def atlas_comparison(groups):
    paths = sorted(Path("atlas/catalog").glob("*.json"))
    paths += [certs/name for name in (
        "oblique-frontier-atlas.json", "sphinx-sliding-slot-atlas.json",
        "unit-projection-motif.json", "unit-projection-beta.json",
        "obtuse-binary-closure-drawings.json", "golden-filler-cells.json",
        "golden-filler-deformed.json", "golden-filler-short-side-3.json",
    )]
    for name,faces in groups.items():
        motifs = [shape(faces[0]), shape(next(f for f in faces
                    if min(max(abs(x-y) for x,y in zip(row,shape(faces[0])[0]))
                           for row in shape(f)) > 1e-8))]
        margins = []
        for path in paths:
            contents = read(path)
            for record in contents if isinstance(contents,list) else [contents]:
                if record.get("id",path.stem).startswith("cairo-ring-"):
                    continue
                pentagons = [shape(f) for f in record.get("faces",[]) if len(f)==5]
                if not pentagons:
                    continue
                scores = [min(max(abs(x-y) for x,y in zip(motif[0],s))
                              for face in pentagons for s in face) for motif in motifs]
                margins.append((max(scores), record.get("id",path.stem)))
        print(name, "nearest catalog", min(margins))
    for (a,af),(b,bf) in combinations(groups.items(),2):
        score = max(min(max(abs(x-y) for x,y in zip(shape(f)[0],s))
                        for g in bf for s in shape(g)) for f in af)
        print(a,b,score)

if __name__ == "__main__":
    verify_families()
    drawings = {r["id"]:r for r in read(certs/"cairo-ring-drawings.json")}
    nominal = {"239":(239,6,K(1)/2), "575":(575,7,None), "759":(759,1,None),
               "906":(239,6,(21*w+16)/97), "46":(46,None,K(3)/4),
               "49":(49,None,K(1)/4)}
    groups = {name:verify(*args,drawings.get("cairo-ring-"+name))
              for name,args in nominal.items()}
    atlas_comparison(groups)
