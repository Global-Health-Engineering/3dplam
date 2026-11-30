# data/metadata

Descriptions of the data in [`../derived/`](../derived/).

| File | Contents |
| ---- | -------- |
| [`codebook.csv`](codebook.csv) | One row per column of every derived CSV |

## codebook.csv

| Column | Meaning |
| ------ | ------- |
| `file_name` | Path of the derived CSV, relative to [`data/`](../) |
| `variable_name` | Column name, exactly as in the CSV header |
| `variable_type` | `categorical`, `numeric, continuous`, `date` or `text` |
| `variable_values` | Observed values or range |
| `description` | What the column records |
| `unit` | Unit of measurement, or `NA` |

The raw files in [`../raw/`](../raw/) are described in the README of
each raw folder.
