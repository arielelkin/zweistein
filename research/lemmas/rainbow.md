# Periodic alternatives for rainbow triangles

**Proved.** [Independent review](../reviews/rainbow.md) passed. This is a combinatorial lemma
about the regular triangular lattice. It assumes no metric properties
of a source tiling.

## Statement

Give every undirected edge one of three labels 0, 1, 2. Require the three
edges of each unit triangle to have distinct labels. At each vertex read
the six edges counterclockwise, up to cyclic shift. Fix any set of allowed
words, common to all vertices. If an infinite labeling exists, there is
one with a period lattice of index **at most eight**. In particular this
holds for lists closed under reversal, and we can take the allowed list
to be just the words seen in an infinite example.

There is no assertion about preserving frequencies, occurrence of every
allowed word or constraints outside individual vertex words and triangles.
Applying this lemma to polygons requires a separate geometric reduction
and reassembly.

## Six periodic examples

Consecutive labels differ. Classify the cyclic words by multiplicity.

* Write $A_i$ for the alternating word omitting $i$.
* Write $B_{ij}$ for the word with three copies of $i$ and one of $j$.
  There is only one because the copies of $i$ must alternate with the
  other three entries.
* For multiplicities $(2,2,2)$, some equal pair is opposite. Otherwise
  equal pairs would all be distance two, pairing each parity class
  of three positions internally. With one opposite pair fixed, either
  the two remaining pairs are also opposite or neither is. In the first
  case the words are 012012 and 021021. In the second the word is 010212
  up to relabeling and cyclic shift.

Thus there are 14 cyclic words, or 13 with reversal. Only 012012 and
021021 exchange under reversal.

Use integer coordinates with basis vectors at angles 0 and 60 degrees.
The following table gives periods $(m,0)$ and $(k,n)$. In each row the
triples give labels in directions $(1,0),(0,1),(-1,1)$ at vertices
$0\le x<m$, $0\le y<n$, in order with $x$ changing fastest.

| m | n | k | Triples | Cyclic words used |
|---|---|---|---|---|
| 1 | 1 | 0 | 102 | 021021 |
| 1 | 2 | 0 | 102 120 | 010212 |
| 3 | 1 | 1 | 010 202 121 | $A_0,A_1,A_2$ |
| 2 | 2 | 1 | 010 212 021 201 | $B_{02},B_{20}$ |
| 3 | 2 | 2 | 021 101 202 212 120 010 | $A_2,B_{20},B_{21}$ |
| 4 | 2 | 3 | 102 212 120 010 020 101 202 121 | $A_0,A_2,B_{01},B_{21}$ |

Read each missing direction from the opposite endpoint, reducing
coordinates by the indicated periods. Direct inspection gives the last
column. In particular consecutive labels everywhere differ, which ensures
every triangle is rainbow since every pair of its edges meets.

## Two exceptional lists

Suppose no row fits the list, even after permuting labels. Then only
$A$ and $B$ words remain. Draw an arrow $i\to j$ for each allowed
$B_{ij}$. By rows three through six respectively,

1. at most two $A$ words are allowed,
2. opposite arrows cannot both occur,
3. if $A_i$ is allowed, $i$ has at most one outgoing arrow,
4. if $A_i,A_j$ are allowed, they cannot both have arrows to the third label.

If there are no $A$ words, complete the arrows arbitrarily to a tournament.
Two vertices have outdegree at most one and their $A$ words can be added.
Indeed they cannot both point to the third because one already points
to the other. With one $A_i$ word, first complete the tournament giving
$i$ at least one incoming arrow, which is possible by condition 3. Then
add another $A$ as above. With two $A$ words, say $A_1,A_2$, we may assume
$1\to2$ after interchanging 1 and 2 and filling this arrow if missing.
If missing, condition 4 lets us choose as tail a vertex lacking an arrow
to 0. Now $1\to0$ is absent and we may fill $0\to1$. Either orientation
can be used for a missing final arrow. Up to renaming, the two resulting
lists are

$$
S=\{A_1,A_2,B_{01},B_{02},B_{12}\},\qquad
T=\{A_1,A_2,B_{02},B_{10},B_{21}\}.
$$

## Testing six neighbors

Fix a central vertex and number the six neighbors $u_i$ cyclically.
Let $w_i$ be the radial labels. Across the edge from $u_i$ to
$u_{i+1}$, the triangle outside the center has two further edges,
one from each endpoint. They must have labels $w_i,w_{i+1}$ in some
order. Set a bit $t_i=1$ if the edge from $u_i$ has label $w_i$ and
$t_i=0$ if they are swapped.

For three successive radial labels $abc=w_{i-1}w_iw_{i+1}$ the
neighbor $u_i$ has word, starting with the edge back to the center,

$$
(b,\ 3-a-b,\ L,\ e,\ R,\ 3-b-c),\qquad
L=\begin{cases}a&t_{i-1}=0\\b&t_{i-1}=1\end{cases},\quad
R=\begin{cases}c&t_i=0\\b&t_i=1\end{cases}.
$$

Here $e$ is the remaining outward edge. The table gives possible pairs
$t_{i-1}t_i$, taking the union over $e=0,1,2$ and checking the displayed
word for membership. Reversing $abc$ reverses the pair since these two
lists are closed under reflection.

| abc | S | T |
|---|---|---|
| 010 | none | 00, 11 |
| 012 | 11 | 11 |
| 020 | 00 | 01, 10 |
| 021 | none | 11 |
| 101 | 11 | 01, 10, 11 |
| 102 | 11 | 11 |
| 121 | all | 00, 11 |
| 202 | 01, 10, 11 | 00, 11 |
| 212 | all | 01, 10, 11 |

For $S$ every word except $A_1$ contains 010. In $A_1=020202$ each
020 forces both bits zero, contradicting the intervening 202.

For $T$ each 020 forces a bit change.

* $A_1=020202$ requires exactly three changes around a cycle, impossible.
* In $B_{02}=010102$ the cyclic triple 020 is flanked by 102 and 201,
  both forcing 11.
* In $B_{21}=020212$ the triple 212 is flanked by 021 and 120, both
  forcing 11. Thus only the single 020 changes the bit, impossible.

Only $A_2=010101$ and $B_{10}=012121$ could survive. The former contains
101, which forces the neighbor word to contain 202 by the displayed
formula. The latter contains 121, forcing 020. Neither surviving word
contains either required triple. Thus the restrictions already give
a contradiction within two neighbor steps. This proves the statement.

## Independent finite checks

[The checker](../searches/rainbow.py) reads the six examples directly,
verifies both local exclusions by enumerating cyclic rings of compatible
neighbors without using the bit table, and checks all $2^{14}$ cyclic
lists by inclusion under the six label permutations. It uses only Python
in the pinned environment, with assertions on, no randomness or time
limit. The preliminary search for examples is discarded reconnaissance.
The proof needs only the tables above.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/rainbow.py
```

The check completed with 16,225 lists admitting a periodic example and
159 excluded. For $S$ no center survives the first ring. For $T$ the
first ring leaves exactly 010101 and 012121, then neither survives.
