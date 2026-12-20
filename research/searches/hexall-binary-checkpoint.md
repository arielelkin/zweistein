# Binary hexagons, paused 20 December 2026

No binary theorem. [Tests](../lemmas/hexall-binary-tests.md).
[Partial producer outcomes](../certificates/hexall-binary-partial.json)
cover 21 of 46 word orbits. Nine old cases replayed in the second session
before interruption, 000011000011, 000101111100, 000001111110,
000011111100, 000101000101, 000111000111, 001001000101, 001001000111,
001001110110. Eight earlier scratch checks included 001001111010,
001001111100, 001011001001 and 010101001011. Repeat all using the
retained checker, which gained the alternating test at pause.
New producer UNSAT decisions 010101000011, 010101000001 and
000001111111 await replay. Exploratory searches can drop frequency
variables and retain mixed occurrence and corner cover. All claims
await full replay and review.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_binary.py

[Seeds](../certificates/hexall-binary-seeds.json) hold provisional
gluings, disk exclusions and rays for the 25 remaining keys.
Use one key at a time with the optional producer, for example

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_binary_produce.py 000101000011

Each disk lists center, radius and explicitly missing native triples.
Each ray lists block start and integer deviations. Interrupted models
and seeds are open. Check output before promotion. Python 3.12.16,
Z3 4.16.0. No realized tiling. Remaining keys

000001000000, 000001000001, 000011000000, 000011000001, 000011111110, 000011111111, 000101000000, 000101000001, 000101000011, 000101111110, 000101111111, 000111000000, 000111000001, 000111000011, 000111000101, 001001000000, 001001000001, 001001000011, 001001111110, 001001111111, 001011000001, 001011000011, 001011000111, 010101000000, 010101000111.
