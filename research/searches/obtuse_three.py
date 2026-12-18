"""Incidence search in the three-length, obtuse (5,7) domain."""
from time import monotonic
from functools import lru_cache
from obtuse_four import Sweep,ROOT,substitute,extend,either,word_pair,primitive
from obtuse_four_lift import offer,requirements
from unrestricted_obtuse import palettes,count,equation,find_torus,verify_torus


def cases():
    for words in palettes(3):
        if len(set(sum(words,())))==3:
            yield count(words,0)*count(words,1),words


def bits(mask):
    while mask:
        b=mask&-mask
        yield b
        mask ^= b


def residual(space,terms,rhs=0):
    row=[terms.get(i,0) for i in range(12)]+[rhs]
    for j,r in space:
        if row[j]:
            row=[r[j]*x-row[j]*y for x,y in zip(row,r)]
    return primitive(tuple(row))


def odd_cycle(words,cr):
    # At local vertex 5 every B sees three copies of B at that vertex.
    if not all(r[4:6]==((1,5,-1),(1,4,-1)) for r in cr):
        return False
    # Across each incident edge the native index at side 3 swaps.
    for r in cr:
        for i in (4,5):
            for u in cr:
                if requirements(words,1,r,i)==(1,offer(u,r[i][1])) and r[3][1]==u[3][1]:
                    return False
    return len({r[3][1] for r in cr})==2


def length_conflict(words,space):
    if words[1]!=(0,0,1,1,1,2,2):
        return False
    if not all(not substitute(space,(i,i,i)) for i in range(8,12)):
        return False
    if words[0]==(0,0,0,1,1):
        return (not residual(space,{6:3},2) and not residual(space,{4:3},1)
                and any(not residual(space,{j:1,7:-2},-1) for j in (1,2))
                and any(not residual(space,{j:3,7:3},2) for j in (0,3)))
    if words[0]==(0,0,0,0,1):
        return (not residual(space,{0:3,4:3},2) and not residual(space,{6:3,7:6},5)
                and not residual(space,{2:1,7:2},1))
    return False


class Tri(Sweep):
    def __init__(self,words):
        super().__init__(words)
        self.keys={b:e for e,v in self.eq.items() for b in bits(v)}
        self.ends={b:tuple(sorted({q for i,j in self.constraints for p,q in ((i,j),(j,i))
                                   if p & b and not q & b})) for b in self.keys}

    @lru_cache(maxsize=32)
    def crowns(self,allowed):
        return super().crowns(allowed)

    def special(self):
        return self.words in [word_pair('00112',f'0{j}02222') for j in range(3)]

    def settle(self,space,path,keep):
        if self.words==word_pair('00011','0001221') and odd_cycle(self.words,keep[1]):
            self.counts['triangle']+=1
            return False
        if length_conflict(self.words,space):
            self.counts['ratio']+=1
            return True
        if self.words[0]==(0,0,1,2,1) and self.words[1] in (
                (0,1,2,1,0,2,2),(0,0,1,1,0,0,2),(1,1,2,2,2,2,2)):
            # An equal or opposite mismatch in the two pairs forces both zero.
            a=residual(space,{0:1,2:-1})
            b=residual(space,{3:1,4:-1})
            if (not a or not b or any(not residual(space,{0:1,2:-1,3:d,4:-d}) for d in (-1,1))):
                if a or b:
                    self.counts['mirror']+=1
                    space=extend(space,a)
                    if space is None: return True
                    space=extend(space,residual(space,{3:1,4:-1}))
                    if space is None: return True
        if self.words==word_pair('00112','0202222'):
            # Three fixed turns on B force impossible closure in these spaces.
            for e in ((7,8,9),(5,6,9)):
                if all(not substitute(space,z) for z in
                       ((9,9,9),(10,10,10),(11,11,11),(5,8,9),e)):
                    self.counts['direction']+=1
                    return True
        if self.special():
            # B sides 0,1,2 read 0j0. The exterior chain from 7 to 6 is
            # palindromic if the angles labelled 5,8 and 9,b agree in pairs.
            if all(not substitute(space,e) for e in ((0,5,9),(0,8,9),(0,5,11),(1,6,7))):
                space=extend(space,substitute(space,(1,6,6)))
                self.counts['palindrome']+=1
                if space is None: return True
        return super().settle(space,path,keep)

    def solve(self,path,keep):
        result=super().solve(path,keep)
        if result is None and (self.special() or self.words==word_pair("00121","1122222")):
            mat=equation(path)
            hands=(1,1,1,-1,-1,-1)*2
            partners=find_torus(self.words,mat,hands,keep)
            if partners:
                verify_torus(self.words,mat,hands,partners)
                return hands,partners
        return result

    def iterate(self,space,available,selected,needed,implied,path):
        self.counts['visit']+=1
        if any(m&implied==m for m in self.masks):
            self.counts['already']+=1
            return
        cand=None
        n=10000
        for mask in needed:
            cur=mask&available
            if not cur:
                return
            if cur.bit_count()<n:
                n=cur.bit_count()
                cand=cur
        if cand is None or selected.bit_count() >= 12:
            self.counts['covered']+=1
            # Finish with rank-increasing branches, retaining all available
            # stars but no longer requiring every selected star to occur.
            self.visit(space,available,path)
            return
        elif n>3 and len(space)>6:
            # Remove options forcing an impossible angle.
            for e,m in self.eq.items():
                if m & available and not m & implied:
                    row=substitute(space,e)
                    if not row:
                        implied |= m
                    elif extend(space,row) is None:
                        available &= ~m
            available=self.reduce(available)
            if not available or selected&~available:
                self.counts['unsupported']+=1
                return
            cand=min((m&available for m in needed),key=int.bit_count)
        for b in bits(cand):
            if not b&available:
                continue
            e=self.keys[b]
            m=self.eq[e]
            new=space if m&implied else extend(space,substitute(space,e))
            if new is not None:
                more=tuple(i for i in needed+self.ends[b] if not i&(selected|b))
                self.iterate(new,available,selected|b,more,implied|m,path+(e,) if new!=space else path)
                available ^= b
            else:
                available &= ~m

    def run(self):
        a=self.reduce(self.alive)
        if not a or not count(self.words,0) or not count(self.words,1):
            return
        if self.words[0] == (0,0,0,1,1) and self.words[1] in ((0,1,2,1,2,0,2),(0,1,2,0,2,1,2)):
            keep=self.crowns(a)
            if keep:
                alive=either(self.wedges[5*h+i][r[i-1],r[i]]
                             for h,cr in enumerate(keep) for r in cr for i in range(len(r)))
                self.visit(ROOT,alive,())
        else:
            self.iterate(ROOT,a,0,tuple(self.covers),0,())


def job(words):
    q=Tri(words)
    q.run()
    return dict(words=[''.join(map(str,w)) for w in words],counts=dict(q.counts),
                quotients=list(q.known.values()),pending=q.pending)


if __name__=='__main__':
    import sys
    for w in sys.argv[1:]:
        t=monotonic()
        d=job(word_pair(*w.split('/')))
        print(w,monotonic()-t,d['counts'],d['pending'][:1],flush=True)
