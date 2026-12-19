"""Regenerate Tables S2 and S3 of the supplementary material of Redzepi et al. 2025
(Brain Sciences 15:1188, doi:10.3390/brainsci15111188) with NumPy's legacy generator, seed 42.

The recipe, in the order the draws are made:

    np.random.seed(42)
    Mean Efficiency (%)  = np.random.uniform(87, 94, 23)      draws 0-22
    Standard Deviation   = np.random.uniform(1.5, 2.8, 23)    draws 23-45
    Sample Size          = np.random.randint(45, 100, 23)     the stream continues (integer draws)
    95% CI               = mean -/+ 1.959964 * SD / sqrt(n)
    np.random.seed(42)                                        Table S3 starts the stream again
    Sensitivity (%)      = np.random.uniform(85, 95, 23)      draws 0-22
    Specificity (%)      = np.random.uniform(85, 95, 23)      draws 23-45
    Processing Time (s)  = np.random.uniform(50, 200, 23)     draws 46-68
    each Table S3 row    = the average over a group of the 23 algorithms (GROUPS, inferred)

The tables print 10 significant digits (trailing zeros dropped): a cell equals the generated
value when the generated value printed with '%.10g' is the published number.

Counted cells (claims.csv): Mean Efficiency rows 1-23 and Standard Deviation rows 3-23. The
script also checks Sample Size, the confidence limits and Table S3; those are reported but are
not counted (see claims.csv). Writes compare.csv and exits non-zero if any cell other than the
three known near-misses differs.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 42
N_ALG = 23
MEAN_LO, MEAN_HI = 87, 94          # Mean Efficiency (%)
SD_LO, SD_HI = 1.5, 2.8            # Standard Deviation
N_LO, N_HI = 45, 100               # Sample Size, randint upper bound exclusive
SENS_LO, SENS_HI = 85, 95          # Sensitivity (%)
SPEC_LO, SPEC_HI = 85, 95          # Specificity (%)
PT_LO, PT_HI = 50, 200             # Processing Time (s)
Z_975 = 1.959963984540054          # scipy.stats.norm.ppf(0.975)

# Table S3 groups (Table S2 row numbers). Not published: inferred by hand from the S3 Mean
# Efficiency column (a split of the 23 means that gives the 8 printed averages; checks.py, obs. 6).
# This assignment is fitted, so no Table S3 cell is counted.
GROUPS = {
    ("Low Efficiency", "Fast"): [11],
    ("Low Efficiency", "Moderate"): [7, 22],
    ("Low Efficiency", "Slow"): [1, 14, 16, 19, 23],
    ("Moderate Efficiency", "Fast"): [15, 18, 20],
    ("Moderate Efficiency", "Moderate"): [5, 6, 17],
    ("High Efficiency", "Fast"): [4, 12, 13, 21],
    ("High Efficiency", "Moderate"): [2, 3, 9],
    ("High Efficiency", "Slow"): [8, 10],
}

# Counted cells: (column, first row, last row), 1-based Table S2 rows.
COUNTED = [("Mean Efficiency (%)", 1, 23), ("Standard Deviation", 3, 23)]
# Published cells one digit away from the generated value (not reproduced).
NEAR_MISS = {("Standard Deviation", 2), ("95% CI Lower (%)", 10), ("95% CI Upper (%)", 22)}

# ---- Table S2 -------------------------------------------------------------------------------
np.random.seed(SEED)
mean_eff = np.random.uniform(MEAN_LO, MEAN_HI, N_ALG)    # Mean Efficiency (%), draws 0-22
sd = np.random.uniform(SD_LO, SD_HI, N_ALG)              # Standard Deviation, draws 23-45 (screen: rows 15-22)
n = np.random.randint(N_LO, N_HI, N_ALG)                 # Sample Size, next integer draws
half = Z_975 * sd / np.sqrt(n)                           # 95% CI half-width
ci_lo, ci_hi = mean_eff - half, mean_eff + half          # 95% CI Lower / Upper (%)

# ---- Table S3 -------------------------------------------------------------------------------
np.random.seed(SEED)
sens = np.random.uniform(SENS_LO, SENS_HI, N_ALG)        # Sensitivity (%), draws 0-22
spec = np.random.uniform(SPEC_LO, SPEC_HI, N_ALG)        # Specificity (%), draws 23-45
ptime = np.random.uniform(PT_LO, PT_HI, N_ALG)           # Processing Time (s), draws 46-68


def grp(x, rows):
    return float(np.mean(x[[r - 1 for r in rows]]))


def same(pub, gen):
    if isinstance(gen, (int, np.integer)):
        return pub == str(int(gen))
    return float(pub) == float(f"{gen:.10g}")


def diff(pub, gen):
    d = float(pub) - float(gen)
    return "0" if d == 0 else f"{d:.2e}"


s2 = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
s3 = list(csv.DictReader(open(HERE / "table_s3.csv", encoding="utf-8")))
gen_s2 = {"Mean Efficiency (%)": mean_eff, "Standard Deviation": sd, "Sample Size": n,
          "95% CI Lower (%)": ci_lo, "95% CI Upper (%)": ci_hi}
gen_s3 = {"Mean Efficiency (%)": mean_eff, "Sensitivity (%)": sens, "Specificity (%)": spec,
          "Processing Time (s)": ptime}

out, results = [], []   # results: (table, column, row, equal)
for i in range(max(len(s2), len(s3))):
    rec = {"S2 row": "", "Algorithm": "", "S3 row": "", "Efficiency Category": "", "Processing Time": ""}
    if i < len(s2):
        rec.update({"S2 row": i + 1, "Algorithm": s2[i]["Algorithm"]})
    if i < len(s3):
        rec.update({"S3 row": i + 1, "Efficiency Category": s3[i]["Efficiency Category"],
                    "Processing Time": s3[i]["Processing Time"]})
    for col, g in gen_s2.items():
        if i < len(s2):
            pub, gv = s2[i][col], g[i]
            gtxt = str(int(gv)) if col == "Sample Size" else repr(float(gv))
            rec.update({f"{col}_published": pub, f"{col}_generated": gtxt, f"{col}_diff": diff(pub, gv)})
            results.append(("S2", col, i + 1, same(pub, gv)))
        else:
            rec.update({f"{col}_published": "", f"{col}_generated": "", f"{col}_diff": ""})
    for col, g in gen_s3.items():
        key = f"S3 {col}"
        if i < len(s3):
            r = s3[i]
            gv = grp(g, GROUPS[(r["Efficiency Category"], r["Processing Time"])])
            rec.update({f"{key}_published": r[col], f"{key}_generated": repr(gv), f"{key}_diff": diff(r[col], gv)})
            results.append(("S3", col, i + 1, same(r[col], gv)))
        else:
            rec.update({f"{key}_published": "", f"{key}_generated": "", f"{key}_diff": ""})
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)


def counted(t, col, row):
    return t == "S2" and any(c == col and a <= row <= b for c, a, b in COUNTED)


bad = []
for t, col, row, ok in results:
    if not ok and not (t == "S2" and (col, row) in NEAR_MISS):
        bad.append((t, col, row))
for t, col, row, ok in results:
    if t == "S2" and (col, row) in NEAR_MISS:
        print(f"near-miss (not reproduced): Table S2 row {row}, {col}: published {s2[row - 1][col]}, "
              f"generated {gen_s2[col][row - 1]:.10g}")
oth = [ok for t, col, row, ok in results if not counted(t, col, row) and not (t == "S2" and (col, row) in NEAR_MISS)]
print(f"Not counted but checked (Sample Size, row 1 SD, confidence limits, Table S3 with inferred groups): "
      f"{sum(oth)} of {len(oth)} equal")
for b in bad:
    print("MISMATCH", b)
cnt = [ok for t, col, row, ok in results if counted(t, col, row)]
print(f"{sum(cnt)} of {len(cnt)} counted cells reproduced (NumPy legacy np.random.seed(42), Table S2).")
sys.exit(0 if not bad and all(cnt) else 1)
