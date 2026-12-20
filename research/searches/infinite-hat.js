// Random-access Hat substitution. See infinite-hat.py for the exact derivation
// from the project's Smith–Myers–Kaplan–Goodman-Strauss / hatviz construction.
// Every pose acts on the unscaled coordinates in §§2–3 of zweistein.md.
// Each root contains the previous root as a child. No finite-patch wrapping.
const InfiniteHat = (() => {
  "use strict";
  const height = Math.sqrt(3) / 2;
  const growth = (3 + Math.sqrt(5)) / 2;

  // H,T,P,F. Each entry is [sixth turns, reflect, type, i, j, p, q].
  // Its displacement is ((i+p*w)/2, sqrt(3)*(j+q*w)/2), w = b/sqrt(3).
  // -1 denotes a single Hat. Other types reference the previous level.
  const seeds = [
    [
      [[0,0,-1,0,0,0,0],[0,0,-1,-3,3,-3,3],[4,0,-1,0,2,-6,0],[4,1,-1,3,3,-3,1]],
      [[0,0,-1,0,0,0,0]],
      [[0,0,-1,0,0,0,0],[5,0,-1,-3,1,-3,1]],
      [[0,0,-1,0,0,0,0],[5,0,-1,-3,1,-3,1]]
    ],
    [
      [[0,0,0,0,0,0,0],[0,0,0,-6,4,0,6],[4,0,0,-9,1,-15,3],[5,0,1,-6,4,-6,4],[0,0,2,-6,-2,-12,0],[0,0,3,3,-1,-3,-3],[2,0,2,3,3,3,3],[2,0,3,-3,7,3,9],[1,0,2,-12,4,-6,10],[4,0,3,-12,0,-18,6]],
      [[0,0,0,0,0,0,0]],
      [[0,0,3,3,-1,-3,-3],[0,0,0,0,0,0,0],[2,0,2,3,3,3,3],[1,0,0,6,6,12,4],[3,0,3,3,9,9,7]],
      [[0,0,3,3,-1,-3,-3],[0,0,0,0,0,0,0],[2,0,2,3,3,3,3],[1,0,0,6,6,12,4],[1,0,3,9,7,15,1],[3,0,3,3,9,9,7]]
    ],
    [
      [[0,0,0,0,0,0,0],[0,0,0,-15,9,3,15],[4,0,0,-30,-2,-36,12],[5,0,1,-18,4,-12,10],[5,0,2,-24,-8,-36,4],[5,0,3,-3,-5,-15,-5],[1,0,2,6,6,12,4],[1,0,3,-9,15,15,19],[0,0,2,-36,6,-18,24],[3,0,3,-36,2,-36,22]],
      [[0,0,0,0,0,0,0]],
      [[5,0,3,-3,-5,-15,-5],[0,0,0,0,0,0,0],[1,0,2,6,6,12,4],[1,0,0,12,18,36,10],[2,0,3,6,24,36,18]],
      [[5,0,3,-3,-5,-15,-5],[0,0,0,0,0,0,0],[1,0,2,6,6,12,4],[1,0,0,12,18,36,10],[0,0,3,18,14,36,0],[2,0,3,6,24,36,18]]
    ],
    [
      [[0,0,0,0,0,0,0],[0,0,0,-39,23,9,39],[4,0,0,-84,-10,-90,36],[5,0,1,-48,6,-30,28],[5,0,2,-63,-25,-93,13],[5,0,3,-9,-17,-39,-11],[1,0,2,12,18,36,10],[1,0,3,-27,41,45,49],[0,0,2,-93,15,-45,63],[3,0,3,-105,3,-87,61]],
      [[0,0,0,0,0,0,0]],
      [[5,0,3,-9,-17,-39,-11],[0,0,0,0,0,0,0],[1,0,2,12,18,36,10],[1,0,0,27,49,99,25],[2,0,3,6,64,102,48]],
      [[5,0,3,-9,-17,-39,-11],[0,0,0,0,0,0,0],[1,0,2,12,18,36,10],[1,0,0,27,49,99,25],[0,0,3,48,36,96,0],[2,0,3,6,64,102,48]]
    ]
  ];

  function rotate(i, j, k) {
    for (let a = 0; a < k; ++a) [i, j] = [(i - 3*j)/2, (i + j)/2];
    return [i, j];
  }

  function extend(next, last) {
    return next.map((type,t) => type.map(([k,m,h,i,j,p,q], n) => {
      const [, , , u,v,s,r] = last[t][n];
      // Common origin correction. The rotations stabilize from level 2.
      const [a,d] = rotate(3,1,k);
      return [k,m,h,3*i-u+a-3,3*j-v+d-1,3*p-s-a+3,3*q-r-d+1];
    }));
  }

  // Orient the same four templates six ways once per level, caching the
  // integer offsets. No high-level world coordinates get rounded to pixels.
  function orient([k,m,h,i,j,p,q], turn) {
    return [(turn+k)%6,m,h,...rotate(i,j,turn),...rotate(p,q,turn)];
  }

  // In the frame of a strip, a direct Hat has turn 1 and a reflected
  // Hat has turn 5. Their three possible forward steps increase i and
  // p by 3. See infinite-hat.md for the contact patterns and padding.
  const stripLength = 16, stripPad = 4*(stripLength-1);
  function longStrips(rows,xmin,ymin,xmax,ymax) {
    const index = new Map(), next = new Int32Array(rows.length).fill(-1);
    const prev = new Uint8Array(rows.length);
    // In this frame let s=1 for a direct Hat and -1 for a reflection.
    // The offsets of vertices 11 and 3 from 0 are (1,s,-3,s) and
    // (4,2s,0,-2s). Match the 120° corner at 3 to the 240° notch at
    // 11 in the next Hat, comparing all four integers in the same frame.
    for (let a=0; a<rows.length; ++a) {
      const row = rows[a], m = row[3], turn = (row[2]+2*m+5)%6;
      const inverse = (6-turn)%6, s = m ? -1 : 1;
      const [i,j] = rotate(row[6],row[7],inverse);
      const [p,q] = rotate(row[8],row[9],inverse);
      index.set([turn,i+1,j+s,p-3,q+s].join(","),a);
      row[6] = turn%3;
      row[7] = [turn,i+4,j+2*s,p,q-2*s].join(",");
    }
    for (let a=0; a<rows.length; ++a) {
      const b = index.get(rows[a][7]);
      if (b!==undefined) {next[a]=b; prev[b]=1}
    }
    // A row intersecting the inner query has enough neighbors in the
    // padded area to decide the threshold, even if its ends are outside.
    for (let a=0; a<rows.length; ++a) if (!prev[a]) {
      let length=0;
      for (let j=a; j>=0 && length<stripLength; j=next[j]) ++length;
      const color = length>=stripLength ? rows[a][6] : 3;
      for (let j=a; j>=0; j=next[j]) rows[j][6]=color;
    }
    const result = [];
    for (const row of rows) {
      if (row[0]>=xmin-5 && row[1]>=ymin-5 && row[0]<=xmax+5 && row[1]<=ymax+5) {
        row.length=7;
        result.push(row);
      }
    }
    return result;
  }

  function create() {
    const rules = seeds.slice();
    const roots = [];
    const templates = [];
    let lastW = NaN;
    const boxes = [];
    function ensure(n) {
      for (let l = roots.length; l <= n; ++l) {
        if (!rules[l]) rules.push(extend(rules[l-1],rules[l-2]));
        const layer = rules[l].map(row => Array.from({length:6},
          (_,k) => row.map(step => orient(step,k))));
        templates.push(layer);
        // Keep the entire saved 1,156-parent patch in its original frame.
        // Subsequently take the rotated third H child at each descent.
        if (l <= 3) roots.push([4,0,0,0,0]);
        else {
          const [k,i,j,p,q] = roots[l-1], u = (k+2)%6;
          const [, , , a,d,e,f] = layer[0][u][2];
          roots.push([u,i-a,j-d,p-e,q-f]);
        }
      }
    }

    // Optional columns 4 and 5 give the enclosing H/T/P/F type at
    // substitution levels 0 and 2. They come from the traversal itself,
    // independent of the metric, visible neighbors and order of drawing.
    // If withStrips is set, column 6 gives the long row direction
    // (0, 1, 2) or 3 for a Hat outside all long rows.
    function query(xmin,ymin,xmax,ymax,x,c,withTypes=false,withStrips=false) {
      if (![xmin,ymin,xmax,ymax,x,c].every(Number.isFinite) ||
          xmin>xmax || ymin>ymax || !(x>0 && x<1 && c>0 && c<.5)) {
        throw new RangeError("Invalid Hat viewport or shape parameters");
      }
      const w = (.5+x+c)/3;
      const extent = Math.max(1,Math.abs(xmin),Math.abs(ymin),Math.abs(xmax),Math.abs(ymax));
      // Keep all four integer coordinates exact, including the larger
      // intermediate products in a rotation. Reject unusable URL inputs.
      if (extent > 2**41) throw new RangeError("Hat camera exceeds numeric precision");
      const pad = withStrips ? stripPad : 0;
      const n = Math.max(5,Math.ceil(Math.log((extent+pad)*32)/Math.log(growth)));
      const inner = [xmin,ymin,xmax,ymax];
      xmin-=pad; ymin-=pad; xmax+=pad; ymax+=pad;
      ensure(n);
      // Exact box unions in each orientation up to a small outward pad.
      // A radius of 5 covers a single Hat about vertex 0 for 0 < w < 2/3.
      if (lastW !== w) { boxes.length = 0; lastW = w; }
      for (let l=boxes.length; l<=n; ++l) {
        boxes.push(templates[l].map(type => type.map(row => {
          let left=Infinity, right=-Infinity, low=Infinity, high=-Infinity;
          for (const [k,,t,i,j,p,q] of row) {
            const [a,b,d,e] = t<0 ? [-5,-5,5,5] : boxes[l-1][t][k];
            const u=(i+w*p)/2, v=height*(j+w*q);
            left=Math.min(left,u+a); low=Math.min(low,v+b);
            right=Math.max(right,u+d); high=Math.max(high,v+e);
          }
          return [left-.001,low-.001,right+.001,high+.001];
        })));
      }

      const result = [];
      function visit(level,t,k,i,j,p,q,outerType) {
        if (level===2) outerType=t;
        const edges=templates[level][t][k];
        for (let a=0; a<edges.length; ++a) {
          const e=edges[a], h=e[2], u=e[0];
          const I=i+e[3], J=j+e[4], P=p+e[5], Q=q+e[6];
          const tx=(I+w*P)/2, ty=height*(J+w*Q);
          if (h<0) {
            if (tx>=xmin-5 && tx<=xmax+5 && ty>=ymin-5 && ty<=ymax+5)
              result.push(withStrips ? [tx,ty,u,e[1],t,outerType,I,J,P,Q] :
                withTypes ? [tx,ty,u,e[1],t,outerType] : [tx,ty,u,e[1]]);
          } else {
            const b=boxes[level-1][h][u];
            if (tx+b[0]<=xmax && tx+b[2]>=xmin &&
                ty+b[1]<=ymax && ty+b[3]>=ymin)
              visit(level-1,h,u,I,J,P,Q,outerType);
          }
        }
      }
      visit(n,0,...roots[n]);
      return withStrips ? longStrips(result,...inner) : result;
    }
    // Follow the large-scale deformation when a slider changes. The
    // expanding eigenspace of the offset recurrence has O/E=(3-i√15)/4.
    // Taking the ratio of the two projections avoids an ever larger jump
    // at distant camera positions. Switching back inverts the change.
    function reframe(cx,cy,oldX,oldC,x,c) {
      const w=(.5+oldX+oldC)/3, v=(.5+x+c)/3;
      if (w===v) return [cx,cy];
      const den=16+24*w+24*w*w;
      const real=(16+12*(w+v)+24*w*v)/den;
      const imag=4*Math.sqrt(15)*(w-v)/den;
      return [real*cx-imag*cy,imag*cx+real*cy];
    }
    return {query, reframe};
  }

  return {create};
})();
