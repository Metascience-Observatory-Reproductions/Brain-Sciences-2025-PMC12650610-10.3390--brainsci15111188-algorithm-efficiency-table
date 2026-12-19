"""Draw the Table S2 values on Figure 4 of the article (overlays/figure_4_overlay.png) and
count how far each plotted dot and confidence-interval end is from its Table S2 value
(figure_comparison.csv, figure4_measured.csv).

Figure 4 is a raster image in the article PDF (page 7, two stacked image strips). Each row of
the two forest plots is one algorithm of Table S2: a dot at its mean efficiency and a grey line
across its 95% CI. The x axes are calibrated from two labelled ticks of each panel (the
gridlines drawn at them); nothing is fitted to the data.

On the right-hand copy of the figure:
  - red ring and red caps: the published Table S2 mean and CI ends of a row, where replay.py
    reproduces the cell;
  - blue cap: a published CI end that replay.py does not reproduce (see README).

Needs PyMuPDF, NumPy, Pillow (installed with matplotlib) and matplotlib. Put the article PDF
(10.3390--brainsci15111188.pdf, from the PMC Open Access bucket) in sources/.
"""
import csv
import io
from pathlib import Path

import fitz
import matplotlib
import numpy as np
from PIL import Image

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.3390--brainsci15111188.pdf"
OUT = HERE / "overlays"
PAGE = 6                     # 0-based: page 7 of the article PDF holds Figure 4

# x-axis calibration, image pixels (columns) of the gridlines at two labelled ticks
PANEL_A_TICKS = ((440.5, 88.0), (1094.5, 95.0))     # panel (a): ticks "88" and "95"
PANEL_B_TICKS = ((1451.0, 86.0), (2029.0, 94.0))    # panel (b): ticks "86" and "94"
PANEL_A_X = (410, 1115)      # plot area of panel (a), image columns
PANEL_B_X = (1420, 2135)     # plot area of panel (b)

# Rows of each panel, top to bottom, with the image row (pixel y) of the row's dot centre
PANEL_A_ROWS = [("Dynamic Causal Modeling", 134), ("Real-time Feedback Systems", 189),
                ("Neural Transformer Models", 243), ("Canonical Correlation Analysis (CCA)", 298),
                ("Bayesian Models", 353), ("Generative Adversarial Networks (GANs)", 408),
                ("Independent Component Analysis (ICA)", 463), ("Advanced ICA", 518),
                ("Multimodal Fusion", 572), ("Dynamic Connectivity Models (DCM)", 628)]
PANEL_B_ROWS = [("Temporal Analysis Models", 91), ("AI Integration Models", 140),
                ("Bayesian Fusion", 189), ("Joint ICA (jICA)", 238), ("Real-time Machine Learning", 287),
                ("Signal Decoding Models", 336), ("Dynamic Network Models", 385),
                ("Supervised Learning Models", 434), ("CCA + Time-Frequency Analysis", 482),
                ("Deep Learning Models", 532), ("Neurofeedback Algorithms", 581),
                ("Graph Theory Models", 630), ("Hybrid Statistical Models", 678)]
TOL = 0.03                   # agreement tolerance, % efficiency (about 3 pixels in (a), 2 in (b))
CREDIT = "Figure 4 of Redzepi et al. 2025 (CC BY 4.0), with the Table S2 values drawn on top."


def figure_image():
    doc = fitz.open(PDF)
    strips = []
    for img in doc[PAGE].get_images(full=True):
        rect = doc[PAGE].get_image_rects(img[0])[0]
        if rect.width > 400:                          # the two full-width strips of Figure 4
            strips.append((rect.y0, Image.open(io.BytesIO(doc.extract_image(img[0])["image"])).convert("RGB")))
    strips.sort(key=lambda s: s[0])
    w = strips[0][1].size[0]
    out = Image.new("RGB", (w, sum(s[1].size[1] for s in strips)), "white")
    y = 0
    for _, s in strips:
        out.paste(s, (0, y))
        y += s.size[1]
    return np.asarray(out)


def calib(ticks):
    (p0, v0), (p1, v1) = ticks
    k = (p1 - p0) / (v1 - v0)
    return (lambda v: p0 + (np.asarray(v) - v0) * k), (lambda p: v0 + (np.asarray(p) - p0) / k)


def measure(img, rows, xr, ticks, dot_mask):
    """Dot centre and CI-line ends of each row, in axis units."""
    _, to_val = calib(ticks)
    r, g, b = (img[..., i].astype(int) for i in range(3))
    dark = np.minimum(np.minimum(r, g), b) < 175   # the grey CI line, the dot and the red dashes it passes under
    out = {}
    for name, y in rows:
        band = dot_mask[y - 8:y + 9, xr[0]:xr[1]]
        ys, xs = np.nonzero(band)
        cx = xs.mean() + xr[0]
        line = dark[y - 1:y + 2, :].any(axis=0)
        line[int(cx) - 12:int(cx) + 13] = True       # the dot (and its anti-aliased rim) covers the line
        lo = hi = int(round(cx))
        while line[lo - 1] and lo - 1 > xr[0]:
            lo -= 1
        while line[hi + 1] and hi + 1 < xr[1]:
            hi += 1
        out[name] = (float(to_val(cx)), float(to_val(lo)), float(to_val(hi)))
    return out


def red_line(img, xr, ticks):
    _, to_val = calib(ticks)
    r, g, b = (img[..., i].astype(int) for i in range(3))
    red = (r > 200) & (g < 60) & (b < 60)
    cols = red[:, xr[0]:xr[1]].sum(axis=0)
    xs = np.nonzero(cols > 0.5 * cols.max())[0] + xr[0]
    return float(to_val(xs.mean()))


def main():
    img = figure_image()
    s2 = {r["Algorithm"]: r for r in csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8"))}
    cmp_ = {r["Algorithm"]: r for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}

    def reproduced(name, col):
        r = cmp_[name]
        return float(r[col + "_published"]) == float(f'{float(r[col + "_generated"]):.10g}')

    r_, g_, b_ = (img[..., i].astype(int) for i in range(3))
    blue = (b_ > 150) & (r_ < 100) & (g_ < 100)
    green = (g_ > 90) & (r_ < 80) & (b_ < 80)
    panels = [("4a", PANEL_A_ROWS, PANEL_A_X, PANEL_A_TICKS, blue),
              ("4b", PANEL_B_ROWS, PANEL_B_X, PANEL_B_TICKS, green)]

    meas_rows, comp_rows = [], []
    fig, axes = plt.subplots(2, 1, figsize=(img.shape[1] / 100, 2 * img.shape[0] / 100 + 1.2), dpi=100)
    for ax in axes:
        ax.imshow(img)
        ax.set_axis_off()
    axes[0].set_title("Figure 4 as published", fontsize=22)
    title_bits = []
    for label, rows, xr, ticks, mask in panels:
        to_px, _ = calib(ticks)
        meas = measure(img, rows, xr, ticks, mask)
        n_dot = n_lo = n_hi = 0
        maxd = 0.0
        for name, y in rows:
            p = s2[name]
            pub = [float(p["Mean Efficiency (%)"]), float(p["95% CI Lower (%)"]), float(p["95% CI Upper (%)"])]
            m = meas[name]
            d = [m[i] - pub[i] for i in range(3)]
            n_dot += abs(d[0]) <= TOL
            n_lo += abs(d[1]) <= TOL
            n_hi += abs(d[2]) <= TOL
            maxd = max(maxd, *map(abs, d))
            meas_rows.append({"panel": label, "algorithm": name, "plotted_mean": f"{m[0]:.3f}",
                              "plotted_ci_lower": f"{m[1]:.3f}", "plotted_ci_upper": f"{m[2]:.3f}",
                              "table_s2_mean": p["Mean Efficiency (%)"], "table_s2_ci_lower": p["95% CI Lower (%)"],
                              "table_s2_ci_upper": p["95% CI Upper (%)"]})
            ax = axes[1]
            ok_m = reproduced(name, "Mean Efficiency (%)")
            ax.plot(to_px(pub[0]), y, "o", ms=17, mfc="none", mec="red" if ok_m else "blue", mew=2.2)
            for v, col in ((pub[1], "95% CI Lower (%)"), (pub[2], "95% CI Upper (%)")):
                c = "red" if reproduced(name, col) else "blue"
                ax.plot([to_px(v)] * 2, [y - 13, y + 13], "-", color=c, lw=3)
        n = len(rows)
        line = red_line(img, xr, ticks)
        comp_rows.append({"panel": label, "rows_plotted": n, "table_s2_rows": n,
                          "dots_within_tol": n_dot, "ci_lower_within_tol": n_lo, "ci_upper_within_tol": n_hi,
                          "tolerance": TOL, "max_abs_diff": f"{maxd:.3f}", "red_line_value": f"{line:.3f}"})
        title_bits.append(f"({label[1]}) {n_dot} of {n} dots and {n_lo + n_hi} of {2 * n} CI ends")
    axes[1].set_title("Figure 4 with Table S2 drawn on top: " + "; ".join(title_bits)
                      + f" equal Table S2 (\u00b1{TOL} %)", fontsize=20)
    handles = [plt.Line2D([], [], marker="o", ls="", ms=14, mfc="none", mec="red", mew=2.2,
                          label="Table S2 mean (reproduced by seed 42)"),
               plt.Line2D([], [], color="red", lw=3, label="Table S2 95% CI end (reproduced)"),
               plt.Line2D([], [], color="blue", lw=3, label="Table S2 95% CI end (published value not reproduced)")]
    axes[1].legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=17, frameon=False)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "figure_4_overlay.png", dpi=60)
    plt.close(fig)

    with open(HERE / "figure4_measured.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(meas_rows[0]))
        w.writeheader()
        w.writerows(meas_rows)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(comp_rows[0]))
        w.writeheader()
        w.writerows(comp_rows)
    for r in comp_rows:
        print(r)
    print("wrote overlays/figure_4_overlay.png")


if __name__ == "__main__":
    main()
