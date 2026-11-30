# data/raw

The test records as they were handed over at the end of the project. The
data files are kept byte for byte as recorded (see
[`../../.gitattributes`](../../.gitattributes)); only their names were
changed, to lowercase with hyphens instead of spaces. Every file in
[`../derived/`](../derived/) can be traced back to them. Do not edit the
data files; corrections belong in
[`../../tools/tidy_data.py`](../../tools/tidy_data.py).

The files are semicolon-delimited, UTF-8 with a byte order mark. Each
folder has a README that describes its tests, compiled from the notes kept
with the records.

| Folder | Tests |
| ------ | ----- |
| [`functional-testing/`](functional-testing/README.md) | Watertightness, even flow, *E. coli* quantification |
| [`material-testing/`](material-testing/README.md) | Heat, UV, outdoor exposure, mechanical fatigue |

## Raw and derived files

| Raw file | Derived file in `../derived/` |
| -------- | ----------------------------- |
| `functional-testing/e-coli-quantification-and-risk-classification.csv` | `ecoli-quantification.csv`, `ecoli-summary.csv` |
| `functional-testing/watertightness-testing.csv` | `watertightness.csv` |
| `material-testing/heat-resistance-testing.csv` | `heat-resistance.csv` |
| `material-testing/uv-resistance-testing.csv` | `uv-resistance.csv` |
| `material-testing/overall-environmental-resistance-structural-testing.csv` | `environmental-exposure.csv` |
| `material-testing/overall-environmental-resistance-weather-data.csv` | `environmental-weather.csv` |
| `material-testing/mechanical-fatigue-testing-funnel-syringe.csv` | `mechanical-fatigue.csv` |
