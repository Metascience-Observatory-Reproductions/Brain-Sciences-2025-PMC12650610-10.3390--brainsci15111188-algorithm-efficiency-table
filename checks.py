"""Consistency checks on Tables S2 and S3 that need no random-number generator.

Reads table_s2.csv and table_s3.csv (transcribed from the supplementary PDF) and prints
numbered observations. Uses only the published numbers.
"""
import csv
import math
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
Z_975 = 1.959963984540054
s2 = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
s3 = list(csv.DictReader(open(HERE / "table_s3.csv", encoding="utf-8")))
M = [float(r["Mean Efficiency (%)"]) for r in s2]
SD = [float(r["Standard Deviation"]) for r in s2]
N = [int(r["Sample Size"]) for r in s2]
LO = [float(r["95% CI Lower (%)"]) for r in s2]
HI = [float(r["95% CI Upper (%)"]) for r in s2]


def sig(txt):
    d = txt.replace(".", "").replace("-", "").lstrip("0")
    return len(d)


# 1. Ranges of the Table S2 columns.
print(f"1. Mean Efficiency {min(M):.4f}-{max(M):.4f} (inside 87-94); SD {min(SD):.4f}-{max(SD):.4f} "
      f"(inside 1.5-2.8); Sample Size {min(N)}-{max(N)} (inside 45-99).")

# 2. Printed precision: 10 significant digits, fewer only where trailing zeros were dropped.
cells = [r[c] for r in s2 for c in ("Mean Efficiency (%)", "Standard Deviation", "95% CI Lower (%)", "95% CI Upper (%)")]
cells += [r[c] for r in s3 for c in ("Mean Efficiency (%)", "Sensitivity (%)", "Specificity (%)", "Processing Time (s)")]
short = [c for c in cells if sig(c) < 10]
print(f"2. {len(cells) - len(short)} of {len(cells)} non-integer cells print 10 significant digits; "
      f"the {len(short)} shorter ones: {', '.join(short)} (a 10-digit value ending in 0 prints shorter; 88.422895 needs two trailing zeros and is a near-miss, obs. 4).")

# 3. Each CI is symmetric about the mean.
asym = [i + 1 for i in range(23) if abs((LO[i] + HI[i]) / 2 - M[i]) > 2e-8]
print(f"3. (lower + upper) / 2 equals the mean within 2e-8 in {23 - len(asym)} of 23 rows; rows that differ: {asym}.")

# 4. CI half-width = 1.959964 * SD / sqrt(n) from the printed SD and n.
bad = []
for i in range(23):
    for name, half in (("lower", M[i] - LO[i]), ("upper", HI[i] - M[i])):
        want = Z_975 * SD[i] / math.sqrt(N[i])
        if abs(half - want) > 2e-8:
            bad.append((i + 1, s2[i]["Algorithm"], name, round(half, 10), round(want, 10)))
print(f"4. CI half-width = 1.959964 * SD / sqrt(n) (z of the normal, not t) within 2e-8 in {46 - len(bad)} of 46 "
      f"CI limits. Exceptions (row, algorithm, limit, published half-width, half-width from printed SD and n):")
for b in bad:
    print("     ", b)

# 5. Row 2 (DCM): the SD that the printed CI implies, against the printed SD.
sd_from_ci = (HI[1] - LO[1]) / 2 * math.sqrt(N[1]) / Z_975
print(f"5. Row 2 (DCM): SD implied by the printed CI = {sd_from_ci:.10g}; printed SD = {s2[1]['Standard Deviation']} "
      f"(the two differ in the 6th-8th digits, 890 vs 809).")

# 6. Table S3 Mean Efficiency: each row is the average of some Table S2 means. Row 1 has one member.
hits = [s2[i]["Algorithm"] for i in range(23) if s2[i]["Mean Efficiency (%)"] == s3[0]["Mean Efficiency (%)"]]
print(f"6. Table S3 row 1 (Low Efficiency, Fast) Mean Efficiency {s3[0]['Mean Efficiency (%)']} equals the Table S2 "
      f"mean of {hits}.")
pairs = [(s2[a]["Algorithm"], s2[b]["Algorithm"]) for a, b in combinations(range(23), 2)
         if abs((M[a] + M[b]) / 2 - float(s3[1]["Mean Efficiency (%)"])) < 1e-8]
print(f"   Table S3 row 2 (Low Efficiency, Moderate) {s3[1]['Mean Efficiency (%)']}: pairs of Table S2 means that "
      f"average to it: {pairs}.")

# 7. 'High Efficiency' rows average only means above 91, which 9 algorithms have.
high = [i + 1 for i in range(23) if M[i] > 91]
print(f"7. {len(high)} Table S2 algorithms have a mean above 91 (rows {high}); the three High Efficiency rows of "
      f"Table S3 average {', '.join(r['Mean Efficiency (%)'] for r in s3 if r['Efficiency Category'] == 'High Efficiency')}.")
