#!/usr/bin/env python3
"""Build the figures, the graphical abstract and the agreement statistics of
the 3DPLAM journal article.

Reads the tidy E. coli dataset in ../data/derived, the renders and photos in
../site/public, and the photos in ./source-photos (taken from M. Gabriel's
thesis). Writes PNG figures (300 dpi or more) and stats.txt, which holds
every agreement statistic quoted in the article, to ./figures.

Usage (from the repository root):  python3 paper/make_figures.py

Needs numpy, scipy, matplotlib, Pillow and a LaTeX installation, because the
chart style (jced.mplstyle) renders text with LaTeX.
"""
import csv
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from matplotlib.ticker import NullLocator  # noqa: E402
from scipy import stats  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DATA = os.path.join(REPO, "data", "derived")
PUBLIC = os.path.join(REPO, "site", "public")
PHOTOS = os.path.join(HERE, "source-photos")
OUT = os.path.join(HERE, "figures")

# Chart styling (LaTeX text, Okabe-Ito colour cycle, inward ticks on all
# sides). The three manifolds take the first three Okabe-Ito colours.
plt.style.use(os.path.join(HERE, "jced.mplstyle"))
# Save at the exact figure size (no tight bbox), so the figure width is the
# width it takes on the page.
plt.rcParams["savefig.bbox"] = "standard"
COL = {"ft1": "#0072B2", "ft2": "#D55E00", "ft3": "#009E73"}
LAB = {
    "ft1": "rPET manifold (commercial funnel)",
    "ft2": "ABS manifold (printed funnel)",
    "ft3": "Stainless-steel reference",
}
# Figures are drawn at the width they take in the manuscript (A4 with 1 in
# margins = 6.27 in), so the point sizes below are the printed sizes.
TEXT_W = 6.27
SMALL = 9
INK = "#000000"
MUTED = "#666666"
THRESH = [1.0, 10.0, 100.0]
BANDS = [("Low", 0.3, 1), ("Intermediate", 1, 10), ("High", 10, 100), ("Very high", 100, 300)]
ECOLI = r"\textit{E.~coli} (CFU/100 mL)"
# Data plots (Figures 5 and 6, graphical abstract): circles only, a bit larger
# and partly transparent, so overlapping points stay visible. The bars in
# Figure 5(b) share the transparency.
AGREE_SIZE = 40
AGREE_ALPHA = 0.75

# Scale bars. Each photo is calibrated on a part of known size that lies
# roughly in the plane the bar refers to (pixels per millimetre in the source
# image). Perspective makes the bars approximate in Figures 1(b), 2 and 3.
#   base foot ring: 77.0 mm (hardware/stl/base.stl)
#   strand-mesh filter support: 37.3 mm diameter
#   membrane: 47 mm diameter
#   1.5 L drinking water bottle: about 90 mm diameter (assumed)
PX_PER_MM = {
    "manifold-assembled": 967 / 77.0,         # foot ring, 967 px wide
    "filter-support-strand-mesh": 1057 / 37.3,
    "manifold-in-use": 482 / 77.0,            # foot ring, 482 px wide
    "manifolds-compared": 142 / 77.0,         # ABS foot ring, 142 px wide
    "filament-machine": 205 / 90.0,           # bottle, 205 px wide
    "ink-membrane-rpet": 320 / 47.0,
    "ink-membrane-abs": 292 / 47.0,
    "ink-membrane-unicef": 321 / 47.0,
}


def font(px):
    for path in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(path, px)
        except OSError:
            continue
    return ImageFont.load_default()


def load():
    raw = {}
    with open(os.path.join(DATA, "ecoli-quantification.csv")) as f:
        for r in csv.DictReader(f):
            raw.setdefault((r["manifold_id"], int(r["sample_no"])), []).append(float(r["cfu_per_100ml"]))
    return raw


def gm(v):
    return math.exp(np.mean(np.log(v)))


def band_boundaries(ax):
    for t in THRESH:
        ax.axhline(t, color=MUTED, lw=0.6, ls=(0, (2, 2)), zorder=1)


def framed_legend(fig, ax, ncol):
    """Legend below the axes, in a thin black frame."""
    fig.legend(*ax.get_legend_handles_labels(), loc="outside lower center", ncol=ncol,
               frameon=True, fancybox=False, framealpha=1, edgecolor=INK)


def panel_label(ax, text):
    ax.set_title(r"\textbf{" + text + "}", loc="left")


def sample_axis(ax, n):
    ax.set_xticks(range(1, n + 1))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlim(0.5, n + 0.5)


def fig_counts(raw):
    sites = list(range(1, 9))
    fig, (a, b) = plt.subplots(2, 1, figsize=(TEXT_W, 5.2), sharex=True)
    off = {"ft1": -0.25, "ft2": 0.0, "ft3": 0.25}
    for ax in (a, b):
        band_boundaries(ax)
        ax.set_yscale("log")
        ax.set_ylim(0.3, 300)
        ax.set_ylabel(ECOLI)
        ax.set_yticks([0.5, 1, 10, 100])
        ax.set_yticklabels(["0.5", "1", "10", "100"])
        for name, lo, hi in BANDS:
            ax.text(1.015, math.log10(math.sqrt(lo * hi) / 0.3) / math.log10(1000), name,
                    transform=ax.transAxes, va="center", ha="left", fontsize=SMALL, color=INK)
    for m in ["ft1", "ft2", "ft3"]:
        xs, ys = [], []
        for s in sites:
            for j, v in enumerate(raw[(m, s)]):
                xs.append(s + off[m] + (j - 1) * 0.05)
                ys.append(v)
        a.scatter(xs, ys, s=AGREE_SIZE, marker="o", color=COL[m], alpha=AGREE_ALPHA,
                  edgecolors=INK, linewidths=0.4, label=LAB[m], zorder=3)
        g = [gm(raw[(m, s)]) for s in sites]
        b.bar([s + off[m] for s in sites], [v - 0.3 for v in g], bottom=0.3, width=0.23,
              color=COL[m], alpha=AGREE_ALPHA, edgecolor=INK, linewidth=0.4, label=LAB[m], zorder=3)
    panel_label(a, "(a)")
    panel_label(b, "(b)")
    sample_axis(b, 8)
    b.set_xlabel("Sample")
    framed_legend(fig, a, ncol=3)
    fig.savefig(os.path.join(OUT, "fig5_counts.png"))
    plt.close(fig)


# Per-point label offsets (points) for the agreement scatter, set by eye to
# avoid collisions.
AGREE_OFFS = {
    "ft1": {1: (-8, 3), 2: (-8, 3), 3: (6, 5), 4: (-8, 4), 5: (6, 4), 6: (-8, 3), 7: (6, 0), 8: (6, 3)},
    "ft2": {1: (6, -5), 2: (6, -5), 3: (6, -5), 4: (-8, -6), 5: (6, -5), 6: (6, -5), 7: (6, -5)},
}


def agreement_scatter(a, raw, label_numbers=True):
    """Printed against reference geometric means, log-log, with the 1:1 line."""
    lim = (0.3, 300)
    a.set_xscale("log"); a.set_yscale("log")
    a.set_xlim(*lim); a.set_ylim(*lim)
    a.set_aspect("equal")
    a.plot(lim, lim, color=MUTED, lw=0.8, zorder=1)
    for m in ["ft1", "ft2"]:
        x = [gm(raw[("ft3", s)]) for s in range(1, 9)]
        y = [gm(raw[(m, s)]) for s in range(1, 9)]
        a.scatter(x, y, s=AGREE_SIZE, marker="o", color=COL[m], alpha=AGREE_ALPHA,
                  edgecolors=INK, linewidths=0.4, label=LAB[m], zorder=3)
        if not label_numbers:
            continue
        for s, xi, yi in zip(range(1, 9), x, y):
            if s not in AGREE_OFFS[m]:
                continue
            dx, dy = AGREE_OFFS[m][s]
            # Sample 8 is one point shared by both manifolds, so its
            # number is black.
            a.annotate(str(s), (xi, yi), xytext=(dx, dy), textcoords="offset points",
                       fontsize=SMALL, color=INK if s == 8 else COL[m], va="center",
                       ha="left" if dx > 0 else "right", zorder=4)
    a.set_xlabel("Reference (CFU/100 mL)")
    a.set_ylabel("Printed manifold (CFU/100 mL)")
    ticks = [1, 10, 100]
    a.set_xticks(ticks); a.set_yticks(ticks)
    a.set_xticklabels(["1", "10", "100"]); a.set_yticklabels(["1", "10", "100"])


def fig_agreement(raw):
    fig, (a, b) = plt.subplots(1, 2, figsize=(TEXT_W, 3.4), gridspec_kw={"width_ratios": [1, 1.15]})
    agreement_scatter(a, raw)
    panel_label(a, "(a)")
    # (b) log10 ratio printed/reference by sample, both manifolds on the
    # sample line (no points overlap at these values).
    b.axhline(0, color=MUTED, lw=0.8)
    for m in ["ft1", "ft2"]:
        d = [math.log10(gm(raw[(m, s)]) / gm(raw[("ft3", s)])) for s in range(1, 8)]
        b.scatter(list(range(1, 8)), d, s=AGREE_SIZE, marker="o", color=COL[m], alpha=AGREE_ALPHA,
                  edgecolors=INK, linewidths=0.4, label=LAB[m], zorder=3)
    sample_axis(b, 7)
    b.set_xlabel("Sample")
    b.set_ylabel(r"$\log_{10}$(printed/reference)")
    b.set_ylim(-1.55, 0.25)
    panel_label(b, "(b)")
    framed_legend(fig, a, ncol=2)
    fig.savefig(os.path.join(OUT, "fig6_agreement.png"))
    plt.close(fig)


def write_stats(raw):
    out = []
    for m in ["ft1", "ft2"]:
        d_all = [math.log10(gm(raw[(m, s)]) / gm(raw[("ft3", s)])) for s in range(1, 9)]
        for label, idx in [("samples 1-7", range(0, 7)), ("samples 1-6", range(0, 6)),
                           ("samples 1-4,6", [0, 1, 2, 3, 5])]:
            d = np.array([d_all[i] for i in idx])
            n = len(d)
            mu = d.mean()
            se = d.std(ddof=1) / math.sqrt(n)
            t = stats.t.ppf(0.975, n - 1)
            w = stats.wilcoxon(d)
            out.append(
                f"{m} {label}: n={n}, mean log10 diff {mu:.3f} (95% CI {mu - t * se:.3f} to {mu + t * se:.3f}); "
                f"GM ratio {10 ** mu:.2f} ({10 ** (mu - t * se):.2f}-{10 ** (mu + t * se):.2f}); "
                f"negative {int((d < 0).sum())}/{n}; Wilcoxon exact p={w.pvalue:.4f}")
        lx = [math.log10(gm(raw[("ft3", s)])) for s in range(1, 9)]
        ly = [math.log10(gm(raw[(m, s)])) for s in range(1, 9)]
        rho = stats.spearmanr(lx, ly)
        out.append(f"{m} Spearman rho (8 samples) {rho.statistic:.2f}, p={rho.pvalue:.4f}")
    for m in ["ft1", "ft2", "ft3"]:
        sds = [np.std(np.log10(raw[(m, s)]), ddof=1) for s in range(1, 8)]
        out.append(f"{m} within-sample SD of log10 counts, samples 1-7: median {np.median(sds):.2f}, "
                   f"range {min(sds):.2f}-{max(sds):.2f}")
    with open(os.path.join(OUT, "stats.txt"), "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


def draw_scale_bar(im, px_per_mm, mm, font_px, corner="br"):
    """Black bar with its length above it, on a white box in one corner."""
    d = ImageDraw.Draw(im)
    f = font(font_px)
    text = f"{mm} mm"
    bar = round(mm * px_per_mm)
    thick = max(3, round(font_px * 0.25))
    pad = round(font_px * 0.4)
    tw = d.textlength(text, font=f)
    box_w = max(bar, tw) + 2 * pad
    box_h = font_px + thick + 3 * pad
    margin = round(font_px * 0.5)
    x0 = im.width - box_w - margin if corner[1] == "r" else margin
    y0 = im.height - box_h - margin if corner[0] == "b" else margin
    d.rectangle([x0, y0, x0 + box_w, y0 + box_h], fill="white")
    d.text((x0 + (box_w - tw) / 2, y0 + pad), text, fill="black", font=f)
    bx = x0 + (box_w - bar) / 2
    by = y0 + box_h - pad - thick
    d.rectangle([bx, by, bx + bar, by + thick], fill="black")


def panel(items, labels, out, height=900, gap=24, placed_in=TEXT_W, label_pt=10, bar_pt=8):
    """Images side by side with bold panel labels above them. Each item is
    (path_or_image, scale) where scale is None or (key in PX_PER_MM, bar mm,
    corner). Labels and scale-bar text print at label_pt and bar_pt when the
    panel is placed placed_in inches wide."""
    ims = []
    for src, scale in items:
        im = src if isinstance(src, Image.Image) else Image.open(src).convert("RGB")
        k = height / im.height
        ims.append((im.resize((round(im.width * k), height), Image.LANCZOS), scale, k))
    W = sum(i.width for i, _, _ in ims) + gap * (len(ims) - 1)
    px = round(label_pt / 72 * W / placed_in)
    bar_px = round(bar_pt / 72 * W / placed_in)
    head = round(px * 1.4) if any(labels) else 0
    canvas = Image.new("RGB", (W, height + head), "white")
    d = ImageDraw.Draw(canvas)
    x = 0
    for (im, scale, k), lab in zip(ims, labels):
        if scale:
            key, mm, corner = scale
            draw_scale_bar(im, PX_PER_MM[key] * k, mm, bar_px, corner)
        canvas.paste(im, (x, head))
        if lab:
            d.text((x + 4, 0), lab, fill="black", font=font(px))
        x += im.width + gap
    canvas.save(out, dpi=(300, 300))


def on_white(src):
    """Flatten a render with a transparent background onto white."""
    im = Image.open(src).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return Image.alpha_composite(bg, im).convert("RGB")


def photo(name):
    return Image.open(os.path.join(PUBLIC, "photos", f"{name}.webp")).convert("RGB")


def photo_figures():
    # Renders are 2000x2000 with a transparent background; crop the empty margins.
    exploded = on_white(os.path.join(PUBLIC, "renders", "assembly-exploded.png")).crop((550, 250, 1450, 1650))
    clamp = on_white(os.path.join(PUBLIC, "renders", "membrane-clamp.png"))
    panel([(exploded, None),
           (photo("manifold-assembled"), ("manifold-assembled", 20, "br")),
           (clamp, None),
           (photo("filter-support-strand-mesh"), ("filter-support-strand-mesh", 10, "br"))],
          ["(a)", "(b)", "(c)", "(d)"], os.path.join(OUT, "fig1_design.png"), height=800)
    panel([(os.path.join(PHOTOS, "filament-machine.png"), ("filament-machine", 50, "tr"))],
          [""], os.path.join(OUT, "fig2_filament_machine.png"), height=685, placed_in=5.5)
    panel([(photo("manifold-in-use"), ("manifold-in-use", 20, "br")),
           (os.path.join(PHOTOS, "manifolds-compared.png"), ("manifolds-compared", 50, "tl"))],
          ["(a)", "(b)"], os.path.join(OUT, "fig3_manifolds.png"), height=700)
    panel([(os.path.join(PHOTOS, f"ink-membrane-{m}.png"), (f"ink-membrane-{m}", 10, "br"))
           for m in ("rpet", "abs", "unicef")],
          ["(a)", "(b)", "(c)"], os.path.join(OUT, "fig4_membranes.png"), height=500, placed_in=5.51)


def graphical_abstract(raw):
    """The printed manifold next to its agreement with the reference."""
    fig, (p, a) = plt.subplots(1, 2, figsize=(TEXT_W, 3.4), gridspec_kw={"width_ratios": [0.9, 1]})
    im = photo("manifold-assembled")
    p.imshow(np.asarray(im))
    p.set_axis_off()
    p.set_title(r"\textbf{3D-printed manifold, about US\$1.30 of filament}", fontsize=SMALL)
    agreement_scatter(a, raw, label_numbers=False)
    a.set_title(r"\textbf{Agreement with a stainless-steel manifold}", fontsize=SMALL)
    fig.legend(*a.get_legend_handles_labels(), loc="outside lower center", ncol=2,
               frameon=True, fancybox=False, framealpha=1, edgecolor=INK)
    fig.savefig(os.path.join(OUT, "graphical_abstract.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    raw = load()
    write_stats(raw)
    fig_counts(raw)
    fig_agreement(raw)
    photo_figures()
    graphical_abstract(raw)
