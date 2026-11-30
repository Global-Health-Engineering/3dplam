# data

Functional and material test data for the 3DPLAM manifold, licensed
[CC BY 4.0](../LICENSE-CC-BY-4.0.md).

| Folder | Contents |
| ------ | -------- |
| [`raw/`](raw/README.md) | The test records as handed over, kept unchanged, with a note on each test |
| [`derived/`](derived/README.md) | Tidy CSVs made from `raw/`, used by the docs, figures and site |
| [`metadata/`](metadata/README.md) | The codebook describing every column of every derived CSV |

Data flow: `raw/` → [`../tools/tidy_data.py`](../tools/tidy_data.py) →
`derived/`, documented in `metadata/`. To regenerate `derived/`, run
`python3 tools/tidy_data.py` from the repository root.

## Headline result

Two 3D-printed manifolds (rPET, ABS) were compared with a steel Millipore
reference at 8 sample sites (16 comparisons). **12 of 16** match the
reference risk category exactly, and **15 of 16** are acceptable with the
5 % boundary-tolerance rule. See [`derived/README.md`](derived/README.md)
for the details and the sample sites.
