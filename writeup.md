# Four months in search of two tiles

In August 2026 we set out to find an **aperiodic pair of convex polygons**. Could two shapes cover the plane without gaps or overlaps, yet make a repeating pattern impossible?

A polygon is **convex** if none of its corners point inward. If even one interior angle is greater than 180°, the polygon is **concave**.

[Michaël Rao’s classification](https://arxiv.org/abs/1708.00274) ruled out a single convex polygon. If one tiles the plane at all, it can also make a repeating pattern. Robert Ammann had shown how to force aperiodicity with [three convex tiles](https://arxiv.org/abs/0912.3814), two pentagons and a hexagon. **Was the minimum two or three?**

The [Hat](https://arxiv.org/abs/2303.10798) shows what one **concave** tile can do. Small clusters of Hats recur, but no shift of the entire tiling in any direction will ever bring every tile back into alignment. That holds for **every** way of tiling the plane with Hats.

![The red arc marks a 270° interior angle of the Hat. On the right, the orange Hat fits among other copies of itself.](research/figures/trajectory-hat.svg)

## What would count as a solution?

We had to find one way to tile the plane with our pair and rule out **every** way of making it repeat. The geometry alone had to do the work. We couldn’t mark edges to tell you which ones to match. You could rotate or flip either tile, let a corner land partway along a neighbor’s edge, or use just one of the two shapes.

That last freedom immediately ruled out triangles. Take any triangle and rotate a second copy by half a turn around the midpoint of one side. Together they make a parallelogram you can repeat forever, leaving the other shape unused.

![The dot on the shared side marks its midpoint. A half-turn swaps the two triangles. Color distinguishes the copies.](research/figures/trajectory-triangle.svg)

Any convex quadrilateral can also tile the plane periodically on its own. Both our tiles needed at least five sides.

Our [research plan of 15 August](https://github.com/arielelkin/zweistein/blob/d4e63b6c7c90c14598d21ac74d8742b73a7fe057/exact-candidate-falsification.md) divided the work among teams of AI agents. Some would design tiles. Others would look for repeating arrangements that disqualified them. Fresh readers would check the proofs. On 27 September we [widened the brief](https://github.com/arielelkin/zweistein/commit/ad2e020b7ad10bd8922ff36b97b1425b5df2327d). If we could prove that no pair worked, we’d have shown that Ammann’s three tiles were the best possible.

## The other end of the edge

By 3 October we had a pentagon and a hexagon whose corners could fit around a point in 94 ways, counting the order of the tiles and which ones we’d flipped.

Then we followed each shared edge to its other end. The same two tiles had to be there, with the right corners, in the opposite order around the new point. Only 12 arrangements had compatible neighbors there. Now those 12 could rely only on each other. [A second pass left zero](https://github.com/arielelkin/zweistein/blob/487b1ebff8afbe23c75308a76d0e3e907f3ef7a8/research/reviews/joint-5-6-two-ended-review.md). This pair couldn’t tile the plane.

Our August plan had mentioned the Hat only as a test for our software. Now it offered a way around this problem. If we could cut each Hat into convex pieces of just two shapes, we’d immediately have a tiling of the plane. How much of the original pattern would the pieces remember?

On 12 October we tried cutting the Hat into four identical convex pentagons. Unfortunately, three of those same pentagons made a regular hexagon.

![Four identical pentagons make a Hat. Three make a hexagon that repeats like a honeycomb.](research/figures/trajectory-honeycomb.svg)

We stretched the Hat and moved the point where the cuts met. The only way to keep that arrangement of cuts and use at most two shapes brought us straight back to the honeycomb.

With Penrose tiles we tried cutting *across* the old boundaries. We took two kinds of diamond, cut each into triangles and quadrilaterals, and joined pieces from neighboring diamonds. [Two kinds of pentagon covered the plane](https://github.com/arielelkin/zweistein/blob/6b9f087dce3cdd6b51a17f4d85edb9393fb4708e/research/searches/ammann-bipartite-tree-pentagons-2026-10-14.md). But the triangles were interchangeable. We could do the very same operation on a regular grid of just the thin diamonds, or just the fat ones. Each pentagon could tile alone.

## The October near miss

You can draw the Hat in fourteen steps of two different lengths. Keep the turns fixed and change the ratio of the two lengths. The outline still closes, giving a family of Hat relatives.

![The green steps stay the same length while the orange steps change. Two consecutive green steps form one straight side.](research/figures/trajectory-family.svg)

On 19 October we studied [Teruhisa Sugimoto’s drawing](https://arxiv.org/pdf/2404.00534v5#page=14) of a relative of the Hat cut into four pentagons and a heptagon, a seven-sided tile. Three pentagons matched. Could we make the fourth match?

There was a catch. In Sugimoto’s drawing the two step lengths were equal. That particular Hat relative can repeat if you allow flips. Any cut we made inside it would repeat too.

In a separate experiment that day we let two junctions move around inside the ordinary Hat. We required the cuts to end at four particular corners, and we allowed only pentagons and hexagons.

Only in December did we learn how close we’d come. Andrew Bayly had [recorded a solution by 8 October](https://github.com/andrewbayly/aperiodic_convex_polygons/blob/6b56f8bf1c1b5d666f761897b975fd97a10a9ee5/NOTES.md), eleven days before we studied Sugimoto’s drawing. He had four matching pentagons and a heptagon inside a Hat relative with two different step lengths. We’d tried changing the proportions, moving the cuts and using a heptagon. We’d tried those things in separate experiments.

By late October we were also generating shapes to see what would grow. On one grid we made every convex outline we could by joining up to eight little kites. That gave us six shapes. All six could repeat alone. Our [discovery log for 25 October](https://github.com/arielelkin/zweistein/blob/d18392c901dc3b24cd51bcc1258bbaeadb58819a/discovery-log.md) records “zero live leads”.

## Can a tile decide what happens far away?

We turned the search around. We’d decide what a tile should force its neighbors to do, then work backwards to the shape.

In November we tried building a crossroads. Give a pentagon one right angle and arrange things so that four of those angles have to meet. Fit heptagons between the crosses. Could the way we turned a heptagon at one crossing dictate what happened at the next?

We got [two crossings to share two heptagons](https://zweistein.arivibes.com/#experiments=directed-four-right-crosses) in a patch of fourteen tiles.

![Four pentagons meet at each red dot. The two crosses share the dark green heptagons.](research/figures/trajectory-crosses.svg)

The trouble was how far that decision reached. The heptagons had to form parallel chains, and every chain would repeat by the same step. The pentagons would follow along. Any tiling of the plane that grew from this patch would have to repeat.

Another design let two pentagons sit side by side along one heptagon edge. We had [64 ways to fill the three gaps](https://zweistein.arivibes.com/#experiments=hosted-three-pentagon-caps) this left. In eight of them we could fit a neighbor at each of the next six spots. In all eight, two of those neighbors couldn’t be there at the same time.

On 1 December we changed the lengths at the crossroads so two heptagons could join either way round. Both ways worked until we tried to fill the next corner. Turning the join around left a gap of 104°. None of our corners fitted.

## The race to grow or repeat

We set two programs to work on the same shapes. One tried to grow a patch as far as possible. The other tried to make it repeat. Could the programs pick the Hat out of a lineup?

Given eleven outlines without their names, the test [ranked the Hat first](https://zweistein.arivibes.com/#experiments=smith-hat-control). But [adding one kite](https://zweistein.arivibes.com/#experiments=smith-hat-neighbors) gave us two more shapes that grew impressively. One could repeat with just six tiles, the other with four.

Of 1,000 new convex pairs, fourteen passed our corner test together while each tile failed alone. Could we fit neighbors along every side? Thirteen pairs failed there. The last could cover each side separately, but the neighbors wouldn’t join up around the corners.

In another experiment, a patch of regular pentagons and irregular hexagons grew from a single contact to [161 tiles](https://zweistein.arivibes.com/#experiments=regular-pentagon-deep-crown). Then we found that [two of each tile made a repeating block](https://zweistein.arivibes.com/#tiling=crown-4&cell=1).

![A patch of 161 tiles and a four-tile repeat using the same two shapes. Copies of the four highlighted tiles cover the plane.](research/figures/trajectory-crown.svg)

By 2 December we’d settled another [45 pentagon and heptagon pairs](https://zweistein.arivibes.com/#experiments=q6-changed-angle-collars). Thirty-nine couldn’t tile the plane. Six could repeat. That day we published our [collection of tilings](https://zweistein.arivibes.com/#tiling). Many of its patterns were the very things we’d spent weeks trying to avoid.

## Which pairs could still work?

On 18 December we revisited several earlier ideas. A [new cut of the Penrose diamonds](https://zweistein.arivibes.com/#experiments=penrose-spoke-transfer) led back to the same interchangeable triangles. In a pinwheel pattern, two little triangles each had only one way to join their neighbors to make a pentagon. [The two pentagons overlapped](https://zweistein.arivibes.com/#experiments=pinwheel-forced-overlap).

There was also a problem with our [Fibonacci rows](https://zweistein.arivibes.com/#tiling=staggered-fibonacci-voronoi). Long and short gaps followed a sequence that never repeated along a row. Slide the whole design up by two rows, though, and everything lined up.

![The spacing between dots varies along each row. Two rows up, each dot and its surrounding hexagon have an exact copy.](research/figures/trajectory-rows.svg)

We [crossed two sets of stripes](https://zweistein.arivibes.com/#tiling=golden-stripe-hexagons) and let each crossing shift the seams. That broke every repeat. It also took at least three shapes. In a sample of 400 tiles we counted 67 different shapes.

Meanwhile, the effort to prove that no pair could work was paying off. We [showed that a single direction of repeat](https://zweistein.arivibes.com/#results=period) guarantees that the same set of convex tiles can make a pattern repeating in two directions, though you might have to rearrange them. So if a pair could ever repeat, there was a finite block we could repeat to cover the plane. We just didn’t know how big it might be.

We also found a way to rule out repeats using side lengths. Count a length only if you can’t make it by adding or subtracting fractions of the lengths already counted. So 1, √2 and 1 + √2 count as two measurements. If neither tile could cover the plane alone, nine lengths independent in this sense would rule out every repeat. All we had to do was find a pair like that which tiled.

Then we [proved that we couldn’t](https://zweistein.arivibes.com/#results=rank). Any pair that needed both shapes to tile could have at most eight independent lengths.

On 19 December we narrowed down the [two-hexagon search](https://zweistein.arivibes.com/#results=hexagons). If two hexagons have **at least three** distinct side lengths between them and can tile the plane, they can also repeat. A solution with two hexagons would have to get by with just one or two lengths.

We also proved [a restriction on every possible solution](https://zweistein.arivibes.com/#results=contacts). Either a tile had to repeat a side length, or every possible tiling had to put some corner partway along a neighbor’s side. Our eventual answer does both.

## Two halves of a solution

That evening we found two kinds of pentagon with a surprising property. However we tiled the plane with them, we could always trace the same [squares made of twelve pentagons](https://zweistein.arivibes.com/#results=squares). The shapes themselves forced the groups to form. If only they made something less obliging than a square.

Early on 20 December we [cut a Hat relative into two pentagons and three hexagons](https://zweistein.arivibes.com/#results=hat). We proved that even if we erased the outlines of the original tiles, the resulting pattern still couldn’t repeat. But [the hexagons could tile the plane periodically on their own](https://zweistein.arivibes.com/#tiling=switch-h3&cell=1).

![Two kinds of pentagon force a square. Five pieces make a relative of the Hat, but the hexagons can leave it and tile alone.](research/figures/trajectory-groups.svg)

Could we find a cut that forced the pieces back together, as in the square, but gave us an outline that could never repeat?

## The fourth pentagon

By then we’d run a search that finally combined three ideas. We varied the Hat’s proportions, allowed seven-sided pieces and let cuts finish partway along straight edges. When we went back through the output on 20 December, row 817 gave us the right-hand drawing below. All four pentagons were identical, with one flipped relative to the other three.

![In the October drawing the odd pentagon is purple. In the December cut all four orange pentagons match.](research/figures/trajectory-cuts.svg)

Now we had our two convex tiles, **one pentagon and one heptagon**. We could tile the plane with this Hat relative and cut each copy into five pieces. That guaranteed one tiling by the pair.

Later that day, after reconstructing the cut, we looked up who had cited Sugimoto. That’s when we found [Bayly’s October preprint](https://doi.org/10.5281/zenodo.23845916). We’d reached the same construction at different lengths. His computer-assisted argument covered one choice of lengths. Could we prove geometrically that the pieces could never repeat across a whole range of shapes?

Take any heptagon in any tiling. The angles and side lengths force three pentagons into place around it. That leaves a right-angled gap for a pentagon from the **next** group. One of its sides runs straight across the red dot. The short stretch beyond the dot, shown in red, leaves room for the fourth pentagon in just one position.

![In the close-up, the two red segments show where the fourth pentagon meets the blue neighbor above and the green heptagon to its left.](research/figures/trajectory-contact.svg)

One of our reviewing agents found a mistake elsewhere in the proof. We’d said a tile couldn’t extend past a certain corner. There was a counterexample in our own drawing. What mattered was *which way* the edge ran past that corner. We repaired the argument. We also checked that no pentagon could belong to two groups or be left over.

Suppose we could shift the entire tiling so that every tile landed exactly on another. Since the pieces themselves tell us where the groups are, the outlines would repeat with them. This member of the Hat family can never repeat. The pentagon and heptagon therefore form an aperiodic pair. **Two convex shapes suffice.**

Our [independent geometric proof](https://zweistein.arivibes.com/#results=zweistein) covers a region where two lengths can vary independently. Bayly’s October example lies inside it. The original Hat, with step lengths 1 and √3, lies outside it.

On 20 December Bayly posted a [geometric proof for Tile(4, 3)](https://doi.org/10.5281/zenodo.25464560). Look at the right half of his Figure 3. His point P is our red dot. We’d both found that the key to placing the fourth pentagon was a pentagon from the next group.

His new example lies inside our region too. In §8 he cites The Zweistein Project for the two-parameter result.

Try it [with the outlines hidden](https://zweistein.arivibes.com/#explore&parents=0&zoom=0.65). Pick any heptagon and see if you can find its four pentagons. Then [reveal the groups](https://zweistein.arivibes.com/#explore&parents=1&zoom=0.65) to check your answer.

## Postscript

Throughout this account I’ve said *we*. I’d like to switch to *I* for a moment.

I spent four months pursuing a mathematical question. Today I learnt the answer by reading a summary.

I was disappointed to discover that Andrew Bayly had got there first. I’d like to think that what interested me was simply whether two convex polygons could force aperiodicity. But if I’m honest, part of the attraction was the possibility of accomplishing something very few other people could.

Intellectual pursuits were supposed to be different. You could inherit wealth, buy status, outsource labour. But you couldn’t buy mathematical ingenuity. There was something deeply reassuring about that. Now you can rent an increasingly convincing substitute for it.

What troubles me more, though, is something that would have been true even if Andrew’s paper didn’t exist.

In the pursuit of maximum research productivity, I systematically removed myself from the experience of doing mathematics.

I’d spent four months looking forward to the moment it would all fall into place. I wish I’d been there for it.

*— Ariel*
