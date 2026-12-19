# Two excluded single-alias domains for the 01202 pair

18 December 2026. **Proved internally. Independent review requested.**

Use the persistent stars and notation of the
[alpha-host deficit](three-angle-right-alpha-host-deficit.md).
Both species have word (0,1,2,0,2). Assume that among the eight
right-incident slots there is exactly one equal pair of distinct
indexed slots. For a slot at a right corner, write (E,F) for the
labels at the far ends of the slot and its companion at that
corner, respectively. All tiles have one right corner with local
far labels α and β, and one with β and β. The only possible
(E,F) types are (α,β), (β,α), (β,β).

A persistent witness is impossible if the equal pair consists
of two (β,α) slots or two (β,β) slots. Two (α,β) slots
cannot actually match transversely, since their far ends would put
two α corners in the full triple. That domain is covered by the
[deficit](three-angle-right-alpha-host-deficit.md), which requires
an exceptional match.

## Two (β,α) slots

Each species has only one (β,α) slot, so this equal pair crosses
species. An alpha flank cannot be transverse, since there is no
exceptional match involving its (α,β) slot. Its T junction must
use the (β,α) companion as transverse slot. If the match there
uses the same index, its bank has two equal alpha flanks and both
ends α. The opposite bank has both ends β. It cannot be one
side, since neither species has a ββ native side. It cannot be
a same-index two-side bank, by the simultaneous midpoint test.
It cannot be an exceptional two-side bank, since the assumed
exceptional match produces a bank with two α ends. Thus every
alpha flank belongs to an exceptional two-side bank. Each such
bank consists of one alpha flank of each species.

Write x and y for the two indexed alpha flank lengths. The
opposite bank to an exceptional alpha-flank bank has two β ends
and must have two sides and a same-index transverse match.
The sole exceptional match produces α ends, so cannot serve
as the opposite bank. The equal halves of the opposite bank
have length (x+y)/2. They must come from the right corner with
two β neighbors: at the other right corner, a β bank side
would have a transverse side ending in α, which cannot match
same-index. Only one species can supply the needed slot at the
right corner with two β neighbors, because the sole equality is
at the other right corners.

For a fixed disk, let n_S be the number of counted tiles of the
species S supplying that needed slot, using interior reference
points as in the deficit proof. There are n_S + O(R) exceptional
bank events within bounded distance of the disk, since they use
one alpha flank of S each and every S tile has one. Each event
requires the opposite bank to use the second right corner of
two distinct S tiles. Each S tile supplies at most one such
corner, so 2n_S ≤ n_S + O(R), giving n_S = O(R). Events also
consume one alpha flank of the other species each, forcing that
species to have O(R) tiles in the disk. This contradicts the
area lower bound Ω(R²) for the total. If no species supplies the
needed slot, the bank event is impossible directly.

## Two (β,β) slots

Every alpha flank must now be in a two-side bank of two copies
of the same indexed flank, since neither its own slot nor its
transverse companion can use the exceptional match. Its opposite
bank must have two β ends. It cannot be one side because ββ
is absent, and it cannot be a same-index two-side bank by the
midpoint test. The opposite bank therefore uses the exceptional
match. The lengths of its two native sides are the fixed
companion lengths k and l of the exceptional slots. For every
occurring species its alpha flank length is (k+l)/2. Hence both
species cannot occur, since their two indexed alpha flanks
would form a second equal pair. If only one occurs, the
exceptional slots must both belong to it. They lie at its
unique right corner with two β neighbors and are each other's
companions. This gives k=l, so the two internal endpoints
coincide at the midpoint, contradicting the contact block cut.

The mixed port-type cases are outside these exclusions.
No finite computation or new tiling is used.
