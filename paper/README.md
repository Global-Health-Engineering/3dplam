# paper

Figures and statistics of the journal article on 3DPLAM (Journal of Water,
Sanitation and Hygiene for Development). Every chart and every agreement
statistic in the article regenerates from `make_figures.py`.

```bash
python3 paper/make_figures.py
```

Needs numpy, scipy, matplotlib, Pillow and a LaTeX installation (the chart
style in `jced.mplstyle` renders text with LaTeX).

| Path | Contents |
|---|---|
| `make_figures.py` | Builds everything in `figures/` |
| `jced.mplstyle` | Chart style |
| `source-photos/` | Photos taken from the bachelor thesis of M. Gabriel (filament machine, manifolds side by side, ink-test membranes) |
| `figures/fig1_design.png` … `fig6_agreement.png` | Figures 1–6 of the article |
| `figures/graphical_abstract.png` | Graphical abstract |
| `figures/stats.txt` | Paired agreement statistics quoted in the Results (geometric mean ratios, confidence intervals, Wilcoxon and Spearman tests, replicate scatter) |

The E. coli counts come from `data/derived/ecoli-quantification.csv`. The
renders and the other photos come from `site/public/`.

Scale bars on the photos are calibrated on parts of known size (base foot
ring 77 mm, strand-mesh filter support 37.3 mm, membrane 47 mm). Perspective
makes them approximate in Figures 1(b) and 3. The bar in Figure 2 assumes a
bottle diameter of about 90 mm for the 1.5 L drinking water bottle.
