import os

import pytest
from tools.tidy_data import read_handover_csv, tidy_ecoli

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "data", "raw", "functional-testing",
                   "e-coli-quantification-and-risk-classification.csv")


def test_reader_strips_bom_from_first_header():
    rows = read_handover_csv(SRC)
    assert "Name" in rows[0]
    assert not any(k.startswith("﻿") for k in rows[0])


def test_reader_drops_empty_rows():
    rows = read_handover_csv(SRC)
    assert all(any(v.strip() for v in r.values()) for r in rows)


def test_tidy_ecoli_yields_72_measurements():
    measurements, _ = tidy_ecoli(SRC)
    assert len(measurements) == 72          # 8 samples x 3 manifolds x 3 reps


def test_tidy_ecoli_yields_24_summary_rows():
    _, summary = tidy_ecoli(SRC)
    assert len(summary) == 24               # 8 samples x 3 manifolds


def test_derived_summary_row_is_excluded():
    measurements, summary = tidy_ecoli(SRC)
    names = {m["manifold_name"] for m in measurements}
    assert not any("Wrongly assigned" in n for n in names)
    assert len(names) == 3


def test_recomputed_geometric_means_match_the_source():
    _, summary = tidy_ecoli(SRC)
    row = next(r for r in summary
               if r["manifold_id"] == "ft1" and r["sample_no"] == "1")
    assert float(row["geometric_mean"]) == pytest.approx(27.56, abs=0.01)


def test_headline_counts_are_reproduced():
    _, summary = tidy_ecoli(SRC)
    tested = [r for r in summary if r["is_reference"] == "no"]
    assert len(tested) == 16
    assert sum(1 for r in tested if r["matches_reference"] == "yes") == 12
    assert sum(1 for r in tested if r["acceptable_within_5pct"] == "yes") == 15


def test_weather_is_one_row_per_day_with_warning():
    from tools.tidy_data import tidy_weather
    rows = tidy_weather(os.path.join(
        ROOT, "data", "raw", "material-testing",
        "overall-environmental-resistance-weather-data.csv"))
    assert len(rows) == 14
    assert rows[0]["date"] == "2026-05-02"
    assert rows[-1]["date"] == "2026-05-15"
    assert rows[10]["weather_warning"].startswith("Frost")
