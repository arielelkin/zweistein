# Two lengths under one variable gain

18 December 2026. Finite computational results pending independent
review. Assume the [isolation setting](penrose-vertex-isolation.md) and
exactly two lengths. The thick face must use both. Name the minority
length 1. Its necklace is thus 00001, 00011 or 00101 up to rotation and
reversal. The thin face can have either constant word or any of the
three necklaces or their complements up to rotation and reversal.

The [24-case table test](penrose_vertex_two.py) uses the identical
length matching tables as the level-six ternary run in the
[palette note](penrose-vertex-palette.md), now on the initial 430
faces, with the two words fixed. Domains still include 2, which
appears in no table row. One worker, default seed, 90 deterministic
unit limit per case, pinned arisearch, assertions enabled.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00001
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00011
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00101
~~~

| Thick | Thin cases returning OPTIMAL |
| --- | --- |
| 00001 | 00000, 00001, 00011, 00101 |
| 00011 | 00001, 00011, 00101, 11100, 11010 |
| 00101 | 00001, 00011, 11100 |

All twelve other cases returned INFEASIBLE. No independent UNSAT proof.
No geometric closure or extension follows, and additional lengths
cannot be identified with these two and assumed still distinct.
