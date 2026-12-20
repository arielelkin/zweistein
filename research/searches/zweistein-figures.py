"""Reproduce the two explanatory manuscript figures from the fixed-pair data."""
from pathlib import Path
import json
from math import sqrt

root = Path(__file__).resolve().parents[1]
record = json.loads((root / "certificates/switch-heptagon.json").read_text())
poly = record["pieces"]
points = record["points"] + [[546,182], [671,107]]
auxiliary = [17,9,8,7,18]

def sq(a, b):
    x,y = points[a]
    u,v = points[b]
    return (x-u)**2 + 3*(y-v)**2

assert all(sq(a,b) == sq(i,j) for a,i in zip(auxiliary,poly[1])
           for b,j in zip(auxiliary,poly[1]))
assert sq(8,14) == 104**2 and sq(14,7) == 96**2 and sq(8,7) == 200**2
ink = '#172d38'
accent = '#963841'
colors = ['#ffc591','#f0a36d','#ffd7a3','#e68b6e','#91d8cc']
out = []

def begin(view, title):
    out.clear()
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img">')
    out.append(f'<title>{title}</title><rect x="-1000" y="-1000" width="3000" height="3000" fill="#ffffff"/><g stroke-linejoin="round" stroke-linecap="round">')

def save(name):
    (root / "figures" / f"zweistein-{name}.svg").write_text(
        '\n'.join(out + ['</g></svg>', '']))

def xy(i):
    x,y = points[i]
    return x,-y*sqrt(3)

def line(indices, width, color=ink, fill='none'):
    pts = ' '.join('%.3f,%.3f' % xy(i) for i in indices)
    tag = 'polyline' if fill == 'none' else 'polygon'
    out.append(f'<{tag} points="{pts}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>')

def label(x,y,t,z=28,color=ink,weight=700):
    out.append(f'<text x="{x:.2f}" y="{y+0.35*z:.2f}" font-family="Source Sans 3, Noto Sans, sans-serif" font-weight="{weight}" font-size="{z}" text-anchor="middle" fill="{color}">{t}</text>')

def vertex(i,dx,dy,z=24):
    x,y = xy(i)
    out.append(f'<circle cx="{x}" cy="{y:.2f}" r="{z*0.215}" fill="{ink}"/>')
    label(x+dx,y+dy,str(i),z)

begin('-172 -356 944 646','A heptagon Q and four congruent pentagons form a Hat-family tile')
for p,fill in zip(poly,colors):
    line(p,3,ink,fill)
for a,b in [(4,14),(8,16),(15,13),(16,15)]:
    line([a,b],7,accent)
line([*range(13),0],4)
for t,x,y in [('P₁',2,139),('P₂',588,28),('P₃',312,-194),('P₄',99,-57),('Q',291,96)]:
    label(x,y,t,45)
offsets = [(-24,-5),(-23,-2),(-5,25),(4,25),(31,2),(1,25),
           (23,2),(16,-20),(13,-23),(22,-3),(-1,-22),(-22,-18),
           (-21,-14),(0,25),(1,-22),(-26,12),(-31,-3)]
for i,pair in enumerate(offsets):
    vertex(i,*pair)
save('parent')

begin('367 -218 312 189','One neighboring pentagon spans the joint at 14 and forces the fourth pentagon')
for i in [2,4,1]:
    line(poly[i],1.3,ink,colors[i])
line(auxiliary,1.3,ink,'#dadbf5')
y=xy(8)[1]
out.append(f'<path d="M423 {y-10} h10 v10" stroke="{ink}" fill="none" stroke-width="1"/>')
line([4,14],2.7,accent)
line([8,14,7],3.2,accent)
label(526,-190,'Neighboring pentagon',13)
for x,t in [(475,'13/25'),(575,'12/25')]:
    label(x,y-18,t,12,accent)
for x in [423,527,623]:
    out.append(f'<path d="M{x} {y-6} v-2 M{x} {y-27} V{y-34}" stroke="{accent}" stroke-width="0.85"/>')
out.append(f'<path d="M423 {y-30} h200" stroke="{accent}" stroke-width="0.85"/>')
for i,dx,dy in [(8,-9,-8),(14,0,-46),(7,13,5)]:
    vertex(i,dx,dy,13)
for x,d,t in [(438,10,'E'),(402,-7,'A'),(441,-9,'R'),(507,12,'D'),
              (540,12,'B'),(616,11,'U')]:
    label(x,y+d,t,10)
for x,d,t in [(452,47,'Q'),(557,47,'P₂'),(389,-37,'P₃')]:
    label(x,y+d,t,16)
save('contact')

# Window centered on an unreflected copy, with its forced seams picked out.
import runpy
place = runpy.run_path(str(Path(__file__).with_name('heptagon-window.py')))['place']
window = json.loads((root / 'certificates/heptagon-window.json').read_text())
assert window['points'] == record['points'] and window['pieces'] == poly
poses = window['poses']
center = min((p for p in poses if p[2:] == [0,0]),
             key=lambda p:(p[0]-6000)**2 + 3*(p[1]-1800)**2)
cx,cy = center[:2]
begin('-1790 -1380 4180 2640', 'The four joining sides pick out one group in a finite patch')
for pose in sorted(poses, key=lambda p:p == center):
    if abs(pose[0]-cx)>3600 or abs(pose[1]-cy)>1850:
        continue
    points = [(x-cx,y-cy) for x,y in (place(p,pose) for p in window['points'])]
    for i,face in enumerate(poly):
        fill = colors[i] if pose == center else ('#87c6c1' if i == 4 else '#ffe1ba')
        line(face,7,ink,fill)
    if pose == center:
        for a,b in [(4,14),(8,16),(15,13),(16,15)]:
            line([a,b],20,accent)
        line([*range(13),0],17)
save('window')

# Positions for this illustration use the explicit side vectors in §2.
# All equalities are specified symbolically before rounding for display.
begin('0 0 640 244', 'The two possible extra coincidences of pentagon lengths at 75 degrees')
r = sqrt(6-3*sqrt(3))
for j,x in enumerate((r, 1-sqrt(3)*(1-r))):
    b = 1-(1-x)/sqrt(3)
    d = sqrt(3)*b
    base = 62+320*j
    points = [(base+120*u,(-155+120*v)/sqrt(3)) for u,v in
              [(0,0),(d/2,-b/2),(d,0),(d-.5,sqrt(3)/2),(d-.5-x,sqrt(3)/2)]]
    line([0,1,2,3,4],1.7,ink,'#ffe7c6')
    for a in ([3,4] if j == 0 else [4,0,1]):
        line([a,(a+1)%5],3.7,accent)
    label(base+95,16,('x = r','b = r')[j],18,ink)
    for k,(dx,dy) in enumerate([(-15,3),(0,17),(14,3),(10,-10),(-13,-10)]):
        u,v=xy(k)
        label(u+dx,v+dy,'AURUB'[k],14)
    for k,(dx,dy) in enumerate([(-4,15),(5,15),(14,-2),(0,-12),(-13,0)]):
        u,v=xy(k)
        w,h=xy((k+1)%5)
        color=accent if k in ([3,4] if j==0 else [4,0,1]) else ink
        label((u+w)/2+dx,(v+h)/2+dy,'bb1xr'[k],14,color)
save('coincidences')
