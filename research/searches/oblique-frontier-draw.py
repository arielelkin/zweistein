"""Draw the stopped 23-tile prefix and the 180-tile periodic control."""
from fractions import Fraction
from math import sqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent / 'certificates'
OUT=HERE.parent / 'figures' / 'oblique-frontier-shortlist.svg'
COLORS=('#a6bfd1','#e9b880')


def load(name):
    return json.loads((ROOT / f'oblique-frontier-{name}.json').read_text())


def polygon(vertices, origin, scale, attrs):
    u,v=origin
    pts=' '.join(f'{u+scale*x:.4f},{v-scale*y:.4f}' for x,y in vertices)
    return f'<polygon points="{pts}" {attrs}/>'


def patch(row,origin,scale):
    return [polygon(vertices,origin,scale,f'fill="{COLORS[s]}" stroke="#334957" stroke-width="0.85"')
            for s,_,vertices in row['pieces']]


def point(coords):
    return tuple(float(Fraction(a)) + sqrt(5)*float(Fraction(b)) for a,b in coords)


def main():
    old=load('early-period')['deepest']
    gap=load('exact-extension')['extension']['first_empty']
    row=next(row for row in load('shortlist')['positive_controls'] if row['pair']==[29,31])
    u,v=140,151
    scale=9.4
    x,y=point(gap['at'])
    gx,gy=u+scale*x,v-scale*y
    border=4.05
    body=['<svg xmlns="http://www.w3.org/2000/svg" width="688" height="438" viewBox="0 0 688 438" role="img" aria-labelledby="title description">',
          '<title id="title">Oblique frontier extension check and periodic control</title>',
          '<desc id="description">A 23-tile patch has a blocked right-angle gap. A separate certified periodic palette reaches 180 tiles by local growth.</desc>',
          '<rect width="688" height="438" fill="#fcfbf7"/>',
          *patch(old,(u,v),scale),
          *(polygon([point(p) for p in option['vertices']],(u,v),scale,
                    'fill="none" stroke="#c13f43" stroke-width="1.3" stroke-dasharray="3 2"') for option in gap['blockers']),
          f'<circle cx="{gx}" cy="{gy}" r="3" fill="#c13f43"/>',
          *patch(row,(477,214),border),
          f'<circle cx="477" cy="214" r="{border*sqrt(Fraction(row["inside_squared"])):.4f}" fill="none" stroke="#182536" stroke-width="1.5" stroke-dasharray="5 3"/>',
          '<path d="M 26 298 H 255 M 300 383 H 660" stroke="#99a3a6" stroke-width="0.7"/>',
          '<g fill="#182536" font-family="sans-serif">',
          '<text x="26" y="321" font-size="15" font-weight="bold">23-tile patch · 1/7</text>',
          '<text x="26" y="344" font-size="12">Every corner entering the red gap</text>',
          '<text x="26" y="361" font-size="12">overlaps an existing tile.</text>',
          '<text x="300" y="406" font-size="15" font-weight="bold">180-tile patch · 29/31</text>',
          '<text x="300" y="425" font-size="12">12 oriented shapes in a palette with an eight-tile repeat.</text>',
          '</g></svg>']
    OUT.write_text('\n'.join(body)+'\n')


if __name__=='__main__':
    main()
