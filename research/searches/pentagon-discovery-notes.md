# Replaying the five-length pentagon calculation

The [proof and replay commands](../lemmas/pentagons-five-short.md#certificate-and-replay)
use [pentagon_five_short.py](pentagon_five_short.py) and the saved
[certificate](../certificates/pentagon-five-short.json.gz). See the
[review](../reviews/pentagons-five-short.md) for the scope of the solver checks.

Earlier discovery scripts preserve the exploratory calculations.
The command-line runs of `pentagon_five_sep.py`, `pentagon_iter.py`,
`pentagon_project.py`, `pentagon_separate.py`, `pentagon_spurious.py`
and `pentagon_triangles.py` used temporary case files and solver logs
under `/tmp`. Those intermediate files are absent from this repository.
The certificate replay does not require them.
