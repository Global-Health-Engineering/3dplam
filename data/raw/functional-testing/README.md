# Functional testing

Tests of the assembled manifold: whether it holds water, whether water
flows evenly through the membrane, and whether it counts *E. coli* like
the commercial reference.

| File | Test |
| ---- | ---- |
| `watertightness-testing.csv` | Watertightness and even flow through the membrane |
| `e-coli-quantification-and-risk-classification.csv` | *E. coli* counts on the two printed manifolds and the reference |

Both files are semicolon-delimited, UTF-8 with a byte order mark, and are
kept as recorded. The tidy versions are in [`../../derived/`](../../derived/).

## Watertightness testing

Three manifolds were tested:

| id | Base | Filter support | Funnel |
| -- | ---- | -------------- | ------ |
| `wt1` | rPET base V1.2 | rPET filter support V5 | Millipore funnel |
| `wt2` | ABS base V1.2 | ABS filter support V5 | ABS funnel V6.1 |
| `wt3` | UNICEF plastic manifold (2GLAM) | ABS filter support V4 | 2GLAM |

`wt1` and `wt2` are the two prototypes later used for the *E. coli*
comparison. The UNICEF plastic manifold was included for comparison.

The printed manifolds were prepared exactly as for the *E. coli*
comparison: the funnel–base joint was wrapped in electrical tape, and the
syringe was glued into the base with a hard-plastics adhesive to make the
joint airtight.

1. **Leak test.** With the syringe attached and no membrane in place, the
   funnel was filled to the 100 mL mark and left untouched for 2.5 h.
2. **Flow test.** The funnel was filled to the 100 mL mark with water
   coloured with water-soluble ink, and the water was drawn through a
   membrane on the filter support. An evenly coloured membrane shows that
   water flowed through the whole filtration area.

## *E. coli* quantification

Water was collected at 8 sites. Each sample was filtered 3 times on each
of 3 manifolds: the rPET manifold, the ABS manifold and the stainless-steel
Millipore reference. Plates with no visible colonies were recorded as
0.5 CFU/100 mL.

For each sample and manifold, the geometric mean of the 3 counts was
assigned to a risk category: low (< 1 CFU/100 mL), intermediate
(1–10 CFU/100 mL), high (11–100 CFU/100 mL) or very high
(> 100 CFU/100 mL). A printed manifold was counted as correct for a sample
if it gave the same category as the reference, and as wrong otherwise.
[`../../../docs/validation.md`](../../../docs/validation.md) explains the
categories and the 5 % boundary tolerance used in the analysis.

### Sample sites

| # | Site as recorded | Location |
| - | ---------------- | -------- |
| 1 | Limmat, Platzspitz | [map](https://maps.app.goo.gl/R5HYHXrchyp9zU4e9) |
| 2 | Sihl, «Treppen bei der Sihl» | [map](https://maps.app.goo.gl/t2w6ZBqyXtTheTvU8) |
| 3 | Lake of Zürich, Rentenwiese | [map](https://maps.app.goo.gl/Xsy4nUzgeniSF7QS6) |
| 4 | Lake of Zürich, «Aussichtpunkt Riesbach» | [map](https://maps.app.goo.gl/RfrFR1WqzwqbAtgdA) |
| 5 | Irchel Campus, «Ircheltümpel» | [map](https://maps.app.goo.gl/xAfFDwxMpErPbqV17) |
| 6 | Zürichberg, «Resi-Weiher» | [map](https://maps.app.goo.gl/KXh66xjuwYgjUPYf7) |
| 7 | ETH Zürich, CLD building, tap water + 25 mL faecal suspension | [map](https://maps.app.goo.gl/v8skA6kZncdn9hSt8) |
| 8 | ETH Zürich, CLA building, tap water | [map](https://maps.app.goo.gl/57Mg5KN6icj9zju26) |

The derived files use English site names; the translation is listed in
[`../../derived/README.md`](../../derived/README.md).

- **Sample 5** carried so many suspended particles that it could not be
  drawn through completely. Filtration was stopped at about the 20 mL
  mark, so about 80 mL was filtered.
- **Sample 7** is a positive control: about 1,250 mL of tap water from the
  CLD building spiked with 25 mL of a faecal suspension.

### Filtration procedure

1. Disinfect hands with 70 % ethanol.
2. Wipe the upper surface of the filter support and the inside of the
   funnel with a 70 % isopropyl alcohol wipe.
3. Disinfect the forceps with ethanol and a flame.
4. With the forceps, place the membrane gridded side up on the filter
   support.
5. Lock the funnel onto the base.
6. Shake the sample and fill the funnel to the 100 mL mark.
7. With a sterile 1 mL syringe, take 1 mL of the sample from the funnel
   and use it to rehydrate a Compact Dry EC plate.
8. Pull the rest of the sample through the membrane with the 100 mL
   syringe.
9. Remove the funnel.
10. Disinfect the forceps again, as in step 3.
11. With the forceps, transfer the membrane gridded side up onto the same
    plate.
12. Dry the funnel, filter support and any other wet surfaces with a paper
    towel.
