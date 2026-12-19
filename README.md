# Reproducing data in "Systematic Review of Advanced Algorithms for Brain Mapping in Stereotactic Neurosurgery: Integration of fMRI and EEG Data" with a random number generator

**Summary**

- **44 independent values** of supplementary Table S2 ("Detailed Analysis of Algorithms With 95% CI") are reproduced exactly: all 23 "Mean Efficiency (%)" values and 21 of the 23 "Standard Deviation" values.
- The recipe: start NumPy's legacy generator with `np.random.seed(42)`, draw 23 uniform numbers between 87 and 94 (the means), then 23 between 1.5 and 2.8 (the standard deviations), and print each to 10 significant digits.
- The paper presents Table S2 as a synthesis of the reviewed studies: "mean efficiency, standard deviation, and sample size were extracted for each algorithm across all contributing studies ... and no simulated data were used."
- The same stream also gives all 23 "Sample Size" values (the next draws, as integers from 45 to 99), and the 95% confidence limits equal mean ∓ 1.959964·SD/√n from the generated values. These are reported but not counted.
- Main-text Figure 4 plots these Table S2 means and confidence intervals: all 23 dots and 46 interval ends sit within ±0.03 percentage points of Table S2 (overlay below).
- Table S3's 32 cells also equal averages of seed-42 draws, but over algorithm groups that the paper does not publish, so they are not counted either.

## Recipe in plain words

Start NumPy's legacy random generator with `seed(42)`. Its first 23 numbers, stretched to run from 87 to 94, are the 23 "Mean Efficiency (%)" values of Table S2 in printed order. The next 23 numbers, stretched to run from 1.5 to 2.8, are the 23 "Standard Deviation" values. Each is printed to 10 significant digits. That is 44 independent values reproduced, with 6 fitted constants.

## Paper

Saleha Redžepi, Eldin Burazerović, Salim Redžepi, Emina Husović, Mirza Pojskić. "Systematic Review of Advanced Algorithms for Brain Mapping in Stereotactic Neurosurgery: Integration of fMRI and EEG Data". *Brain Sciences* 2025, 15(11), 1188. DOI: [10.3390/brainsci15111188](https://doi.org/10.3390/brainsci15111188). Europe PMC: [PMC12650610](https://europepmc.org/article/PMC/PMC12650610).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary material from the journal, <https://www.mdpi.com/article/10.3390/brainsci15111188/s1> (it is also on Europe PMC as `brainsci-15-01188-s001.zip`: <https://europepmc.org/articles/PMC12650610/bin/brainsci-15-01188-s001.zip>). Open `brainsci-3911787-supplementary.pdf`. On page 4, under "1. Supplementary Results", is "Table S2. Detailed Analysis of Algorithms With 95% CI": 23 algorithm rows (from "Neural Transformer Models" to "CCA + Time-Frequency Analysis") with the columns Mean Efficiency (%), Standard Deviation, Sample Size, 95% CI Lower (%) and 95% CI Upper (%). The counted cells are the whole Mean Efficiency column (rows 1–23) and the Standard Deviation column, rows 3–23. "Table S3. Algorithm analysis with additional metrics" is on page 6. `table_s2.csv` and `table_s3.csv` in this repository are transcriptions of the two tables, so you can check them against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Brain-Sciences-2025-PMC12650610-10.3390--brainsci15111188-algorithm-efficiency-table.git
   cd Brain-Sciences-2025-PMC12650610-10.3390--brainsci15111188-algorithm-efficiency-table
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`, `np.random.uniform`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   near-miss (not reproduced): Table S2 row 2, Standard Deviation: published 2.092809079, generated 2.092890979
   near-miss (not reproduced): Table S2 row 10, 95% CI Lower (%): published 91.62543391, generated 91.62543991
   near-miss (not reproduced): Table S2 row 22, 95% CI Upper (%): published 88.422895, generated 88.4228959
   Not counted but checked (Sample Size, row 1 SD, confidence limits, Table S3 with inferred groups): 100 of 100 equal
   44 of 44 counted cells reproduced (NumPy legacy np.random.seed(42), Table S2).
   ```
   Success is the last line `44 of 44 counted cells reproduced` and exit status 0. The script writes `compare.csv`, with the published value, the generated value and their difference for every cell of Tables S2 and S3.
5. **Check it by hand, without this repository's code.** Paste this into any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   mean_eff = np.random.uniform(87, 94, 23)
   sd = np.random.uniform(1.5, 2.8, 23)
   for i in range(3): print('Mean row', i+1, '%.10g' % mean_eff[i])
   for i in (2, 14, 22): print('SD row', i+1, '%.10g' % sd[i])
   ```
   It prints:
   ```
   Mean row 1 89.62178083
   Mean row 2 93.65500014
   Mean row 3 92.12395759
   SD row 3 2.52072875
   SD row 15 1.626973748
   SD row 23 2.36127897
   ```
   | Printed value | Published cell in Table S2 |
   |---|---|
   | 89.62178083 | Neural Transformer Models, Mean Efficiency (%) |
   | 93.65500014 | Dynamic Connectivity Models (DCM), Mean Efficiency (%) |
   | 92.12395759 | Independent Component Analysis (ICA), Mean Efficiency (%) |
   | 2.52072875 | Independent Component Analysis (ICA), Standard Deviation |
   | 1.626973748 | Signal Decoding Models, Standard Deviation |
   | 2.36127897 | CCA + Time-Frequency Analysis, Standard Deviation |

## Table

Table S2 lists 23 brain-mapping algorithms. The main text points to it in Section 3.1, "Algorithm Performance": "Detailed analysis is available in the Supplementary Materials (Supplementary Results) (Table S2)." The Supplementary Materials list describes it as "Table S2: Detailed Analysis of Algorithms With 95% CI" and Table S3 as "Algorithm analysis with additional metrics".

The Methods (Section 2) say how the values were obtained: "For visual comparison (Figure 4), mean efficiency, standard deviation, and sample size were extracted for each algorithm across all contributing studies. Confidence intervals were calculated using aggregated estimates rather than single-study values, and no simulated data were used."

Data Availability Statement: "No new data were created or analyzed in this study."

## Finding

```python
import numpy as np

# Start NumPy's legacy generator with seed 42
np.random.seed(42)

# Table S2, "Mean Efficiency (%)", rows 1-23: draws 0-22, uniform between 87 and 94
mean_efficiency = np.random.uniform(87, 94, 23)

# Table S2, "Standard Deviation", rows 1-23: draws 23-45, uniform between 1.5 and 2.8
standard_deviation = np.random.uniform(1.5, 2.8, 23)

# Extensions
# The screen matched Standard Deviation rows 15-22. The follow-up search accepted
# Standard Deviation rows 3-14 and the whole Mean Efficiency column on the same stream;
# both are made by the two lines above, because those draws come first in the stream.

# Not counted: "Sample Size", the next draws of the same stream, integers from 45 to 99
sample_size = np.random.randint(45, 100, 23)

# Derived: 95% CI = mean -/+ 1.959964 * SD / sqrt(n), from the unrounded mean and SD
z = 1.959963984540054
for row in range(23):
    half_width = z * standard_deviation[row] / np.sqrt(sample_size[row])
    ci_lower = mean_efficiency[row] - half_width
    ci_upper = mean_efficiency[row] + half_width
    print("%d,%.10g,%.10g,%d,%.10g,%.10g" % (row + 1, mean_efficiency[row], standard_deviation[row],
                                           sample_size[row], ci_lower, ci_upper))
```

- **Ranges and distributions.** Mean Efficiency is uniform on [87, 94); Standard Deviation is uniform on [1.5, 2.8); Sample Size is a uniform integer from 45 to 99. The published values sit inside these ranges (Mean 87.1441–93.7894, SD 1.5447–2.7553, n 46–98; `checks.py`, observation 1).
- **Stream positions.** Mean Efficiency rows 1–23 are draws 0–22; Standard Deviation rows 1–23 are draws 23–45. The screen found SD rows 15–22 (draws 37–44); row 23 is the next draw. Sample Size follows directly after draw 45.
- **Derived columns.** The 95% confidence limits are mean ∓ 1.959963985·SD/√n, computed from the unrounded generated mean and SD, with the normal z rather than a t value. 44 of the 46 limits equal this; the other two are one-digit near-misses (see "Not explained").
- **Table S3.** After `np.random.seed(42)` again, Sensitivity = `uniform(85, 95, 23)`, Specificity = `uniform(85, 95, 23)` and Processing Time = `uniform(50, 200, 23)`. Each of the 8 rows of Table S3 equals the average of these (and of the Table S2 means) over a group of the 23 algorithms. The grouping is not published; it was fitted by hand to the S3 Mean Efficiency column, so no Table S3 cell is counted. `replay.py` checks all 32 cells with that grouping.
- The paper does not say that the values were simulated; it says that "no simulated data were used".

To run and check it, follow "How to reproduce".

## Published vs generated values

Table S2, all rows, generated values printed to 10 significant digits as the table prints them. Bold cells differ. Table S3 is in `compare.csv`.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Algorithm</th><th colspan="2">Mean Efficiency (%)</th><th colspan="2">Standard Deviation</th><th colspan="2">Sample Size</th><th colspan="2">95% CI Lower (%)</th><th colspan="2">95% CI Upper (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>Neural Transformer Models</td><td>89.62178083</td><td>89.62178083</td><td>1.976270396</td><td>1.976270396</td><td>46</td><td>46</td><td>89.05067639</td><td>89.05067639</td><td>90.19288528</td><td>90.19288528</td></tr>
<tr><td>2</td><td>Dynamic Connectivity Models (DCM)</td><td>93.65500014</td><td>93.65500014</td><td><b>2.092809079</b></td><td><b>2.092890979</b></td><td>50</td><td>50</td><td>93.07489102</td><td>93.07489102</td><td>94.23510927</td><td>94.23510927</td></tr>
<tr><td>3</td><td>Independent Component Analysis (ICA)</td><td>92.12395759</td><td>92.12395759</td><td>2.52072875</td><td>2.52072875</td><td>98</td><td>98</td><td>91.62488793</td><td>91.62488793</td><td>92.62302725</td><td>92.62302725</td></tr>
<tr><td>4</td><td>Canonical Correlation Analysis (CCA)</td><td>91.19060939</td><td>91.19060939</td><td>1.759575917</td><td>1.759575917</td><td>86</td><td>86</td><td>90.81872592</td><td>90.81872592</td><td>91.56249286</td><td>91.56249286</td></tr>
<tr><td>5</td><td>Real-time Machine Learning</td><td>88.09213048</td><td>88.09213048</td><td>2.16850477</td><td>2.16850477</td><td>48</td><td>48</td><td>87.47866822</td><td>87.47866822</td><td>88.70559275</td><td>88.70559275</td></tr>
<tr><td>6</td><td>Joint ICA (jICA)</td><td>88.09196164</td><td>88.09196164</td><td>2.27013894</td><td>2.27013894</td><td>98</td><td>98</td><td>87.64250532</td><td>87.64250532</td><td>88.54141796</td><td>88.54141796</td></tr>
<tr><td>7</td><td>AI Integration Models</td><td>87.40658529</td><td>87.40658529</td><td>1.560385537</td><td>1.560385537</td><td>73</td><td>73</td><td>87.04863841</td><td>87.04863841</td><td>87.76453216</td><td>87.76453216</td></tr>
<tr><td>8</td><td>Multimodal Fusion</td><td>93.06323302</td><td>93.06323302</td><td>2.289808307</td><td>2.289808307</td><td>62</td><td>62</td><td>92.49326384</td><td>92.49326384</td><td>93.6332022</td><td>93.6332022</td></tr>
<tr><td>9</td><td>Bayesian Models</td><td>91.20780508</td><td>91.20780508</td><td>1.721681361</td><td>1.721681361</td><td>70</td><td>70</td><td>90.80448314</td><td>90.80448314</td><td>91.61112702</td><td>91.61112702</td></tr>
<tr><td>10</td><td>Generative Adversarial Networks (GANs)</td><td>91.95650804</td><td>91.95650804</td><td>1.584567071</td><td>1.584567071</td><td>88</td><td>88</td><td><b>91.62543391</b></td><td><b>91.62543991</b></td><td>92.28757618</td><td>92.28757618</td></tr>
<tr><td>11</td><td>Temporal Analysis Models</td><td>87.14409146</td><td>87.14409146</td><td>2.733551198</td><td>2.733551198</td><td>78</td><td>78</td><td>86.53745571</td><td>86.53745571</td><td>87.75072721</td><td>87.75072721</td></tr>
<tr><td>12</td><td>Hybrid Statistical Models</td><td>93.78936897</td><td>93.78936897</td><td>2.755321643</td><td>2.755321643</td><td>54</td><td>54</td><td>93.05447697</td><td>93.05447697</td><td>94.52426096</td><td>94.52426096</td></tr>
<tr><td>13</td><td>Advanced ICA</td><td>92.82709849</td><td>92.82709849</td><td>2.550916553</td><td>2.550916553</td><td>80</td><td>80</td><td>92.26811452</td><td>92.26811452</td><td>93.38608245</td><td>93.38608245</td></tr>
<tr><td>14</td><td>Supervised Learning Models</td><td>88.48637377</td><td>88.48637377</td><td>1.8959979</td><td>1.8959979</td><td>58</td><td>58</td><td>87.99842757</td><td>87.99842757</td><td>88.97431998</td><td>88.97431998</td></tr>
<tr><td>15</td><td>Signal Decoding Models</td><td>88.27277477</td><td>88.27277477</td><td>1.626973748</td><td>1.626973748</td><td>75</td><td>75</td><td>87.90456271</td><td>87.90456271</td><td>88.64098683</td><td>88.64098683</td></tr>
<tr><td>16</td><td>Dynamic Network Models</td><td>88.28383157</td><td>88.28383157</td><td>2.389502934</td><td>2.389502934</td><td>92</td><td>92</td><td>87.79555965</td><td>87.79555965</td><td>88.77210348</td><td>88.77210348</td></tr>
<tr><td>17</td><td>Real-time Feedback Systems</td><td>89.1296957</td><td>89.1296957</td><td>2.072198242</td><td>2.072198242</td><td>59</td><td>59</td><td>88.60094204</td><td>88.60094204</td><td>89.65844936</td><td>89.65844936</td></tr>
<tr><td>18</td><td>Neurofeedback Algorithms</td><td>90.67329502</td><td>90.67329502</td><td>1.658649705</td><td>1.658649705</td><td>52</td><td>52</td><td>90.22247718</td><td>90.22247718</td><td>91.12411286</td><td>91.12411286</td></tr>
<tr><td>19</td><td>Deep Learning Models</td><td>90.02361513</td><td>90.02361513</td><td>2.143729983</td><td>2.143729983</td><td>58</td><td>58</td><td>89.47191362</td><td>89.47191362</td><td>90.57531665</td><td>90.57531665</td></tr>
<tr><td>20</td><td>Dynamic Causal Modeling</td><td>89.03860398</td><td>89.03860398</td><td>1.544705077</td><td>1.544705077</td><td>67</td><td>67</td><td>88.66872789</td><td>88.66872789</td><td>89.40848008</td><td>89.40848008</td></tr>
<tr><td>21</td><td>Graph Theory Models</td><td>91.28297026</td><td>91.28297026</td><td>2.682116523</td><td>2.682116523</td><td>84</td><td>84</td><td>90.70940071</td><td>90.70940071</td><td>91.85653982</td><td>91.85653982</td></tr>
<tr><td>22</td><td>Bayesian Fusion</td><td>87.97645702</td><td>87.97645702</td><td>1.836413976</td><td>1.836413976</td><td>65</td><td>65</td><td>87.53001815</td><td>87.53001815</td><td><b>88.422895</b></td><td><b>88.4228959</b></td></tr>
<tr><td>23</td><td>CCA + Time-Frequency Analysis</td><td>89.04501254</td><td>89.04501254</td><td>2.36127897</td><td>2.36127897</td><td>60</td><td>60</td><td>88.4475375</td><td>88.4475375</td><td>89.64248758</td><td>89.64248758</td></tr>
</table>

## Counted and not counted

| Group | Tier | Cells | Fitted constants | Note |
|---|---|---|---|---|
| Standard Deviation, rows 15–23 | Screen's match | 9 | 2 | uniform(1.5, 2.8) draws 37–45; the screen matched rows 15–22 (draws 37–44), row 23 is the next draw of the same recipe |
| Standard Deviation, rows 3–14 | Extension, accepted by the follow-up search | 12 | 2 | uniform(1.5, 2.8) draws 25–36 |
| Mean Efficiency (%), rows 1–23 | Extension, accepted by the follow-up search | 23 | 2 | uniform(87, 94) draws 0–22 |
| 95% CI Lower (%), rows 1–9 and 11–23 | Derived | 22 | 0 | mean − 1.959964·SD/√n |
| 95% CI Upper (%), rows 1–21 and 23 | Derived | 22 | 0 | mean + 1.959964·SD/√n |
| Standard Deviation, row 1 | Not counted | 1 | 0 | equal to uniform(1.5, 2.8) draw 23, but a single cell next to the near-miss in row 2; not tested on its own |
| Standard Deviation, row 2 | Not counted | 1 | 0 | near-miss: printed 2.092809079, draw 24 gives 2.092890979; the printed CI fits the generated SD |
| Sample Size, rows 1–23 | Not counted | 23 | 2 | equal in 23 of 23 rows to randint(45, 100) continuing the stream after draw 45; integer draws are not in the follow-up search's menu, so untested |
| 95% CI Lower (%), row 10 | Not counted | 1 | 0 | near-miss: printed 91.62543391, generated 91.62543991 |
| 95% CI Upper (%), row 22 | Not counted | 1 | 0 | near-miss: printed 88.422895, generated 88.4228959 (one digit fewer) |
| Table S3, all four value columns, rows 1–8 | Not counted | 32 | 0 | equal in 32 of 32 cells after seed 42 again, averaged over groups of the 23 algorithms; the grouping is not published and was fitted to the S3 Mean Efficiency column |

Only the screen's match and the accepted extensions are counted: 44 independent values with 6 fitted constants. The 44 derived and 59 not-counted cells are not added to that number.

## Figure 4 compared with Table S2

Main-text Figure 4 plots the Table S2 rows as two forest plots: a dot at each mean efficiency and a grey line across each 95% CI. `make_overlays.py` reads the dots and line ends from the figure, with the x axes calibrated from two labelled ticks of each panel (nothing is fitted to the data), and writes `figure4_measured.csv` and `figure_comparison.csv`.

| panel | rows plotted | Table S2 rows | dots within ±0.03 | CI lower ends within ±0.03 | CI upper ends within ±0.03 | largest difference |
|---|---|---|---|---|---|---|
| Figure 4a | 10 | 10 | 10 | 10 | 10 | 0.018 |
| Figure 4b | 13 | 13 | 13 | 13 | 13 | 0.029 |

- **Figure 4a** (panel title *Highly Relevant Algorithms*) plots the 10 Table S2 rows it names, each dot at the Table S2 mean and each grey line from the Table S2 lower to upper limit, to the accuracy of the image (about ±0.01).
- **Figure 4b** (panel title *Partially/Low Relevant Algorithms*) plots the other 13 rows in the same way.
- The two near-miss confidence limits (rows 10 and 22) differ from the generated values by far less than the figure can show.

## Figure overlays

On the right-hand copy, each red ring is a Table S2 mean and each red cap a Table S2 confidence limit that `replay.py` reproduces, drawn with the axis calibration read from the figure's own ticks; a blue cap is a published limit that is not reproduced.

![Fig. 4: published, and with the Table S2 values drawn on top](overlays/figure_4_overlay.png)

Fig. 4 of Redžepi et al. 2025 (CC BY 4.0), with the Table S2 values drawn on top.

## Supporting observations

From `python checks.py`, which uses only the published numbers:

1. Every column lies inside its generating range: Mean Efficiency 87.1441–93.7894 (inside 87–94), SD 1.5447–2.7553 (inside 1.5–2.8), Sample Size 46–98 (inside 45–99).
2. 110 of 124 non-integer cells in Tables S2 and S3 print exactly 10 significant digits; the 14 shorter ones are 10-digit values whose trailing zero was dropped, except 88.422895 (a near-miss, below).
3. The lower and upper limits average to the mean within 2e-8 in 21 of 23 rows; rows 10 and 22 do not.
4. The CI half-width equals 1.959964·SD/√n from the printed SD and n in 42 of 46 limits. The four exceptions are both limits of row 2 (DCM) and one limit each in rows 10 and 22.
5. For row 2 (DCM) the SD implied by the printed CI is 2.092890989; the printed SD is 2.092809079. The generated SD is 2.092890979, so the printed CI was computed from the generated value.
6. Table S3 row 1 (Low Efficiency, Fast), Mean Efficiency 87.14409146, equals the Table S2 mean of a single algorithm, Temporal Analysis Models. Row 2 (Low Efficiency, Moderate), 87.69152115, is the average of AI Integration Models and Bayesian Fusion.
7. Nine Table S2 algorithms have a mean above 91; the three "High Efficiency" rows of Table S3 average 92.27251178, 92.32892094 and 92.50987053.

**The authors' own code and data.** None is linked. The Data Availability Statement reads "No new data were created or analyzed in this study", and the Methods say that "no simulated data were used".

## Not explained

- **Standard Deviation, row 2 (DCM).** Published 2.092809079; the generator gives 2.092890979. The digits "890" and "809" are swapped, and the printed confidence limits fit the generated value (observation 5). A transcription or editing slip is one possible explanation.
- **95% CI Lower, row 10 (GANs).** Published 91.62543391; generated 91.62543991. One digit differs.
- **95% CI Upper, row 22 (Bayesian Fusion).** Published 88.422895; generated 88.4228959. The published value has one digit fewer.
- **Table S3 grouping.** Which algorithms make up each of the 8 rows is not stated in the paper; the grouping used by `replay.py` was inferred from the numbers.
- Other seeds were screened for the leftover columns; no hit.

## Open checks

- Whether the integer Sample Size column, which equals `randint(45, 100)` in all 23 rows, should be scored once integer draws are added to the follow-up search.
- Whether the Table S3 grouping can be tied to anything stated in the paper or its Figures 3 and 4.

## Technical notes

- `np.random.uniform(a, b, n)` uses one 53-bit double (two 32-bit Mersenne Twister words) per value and returns `a + (b − a)·u`. Draw numbers above count doubles from the seed.
- `np.random.randint(45, 100)` in the legacy generator draws masked 32-bit words and rejects values outside the range, so after draw 45 the stream is consumed in words, not doubles; the replay simply continues the stream.
- A published cell counts as equal when the generated double printed with `%.10g` is the same number.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-19).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Chance of a coincidental match

This repository counts 44 independent published values in 3 groups, with 6 fitted constants. They carry 455.1 bits of evidence, of which 67.2 bits pay for the search that found them. Across the whole Europe PMC screen (about 1.3 billion number sequences), the chance that unrelated data would match a generator stream this well is less than 1 in a trillion. Not counted: 44 derived and 59 near-miss, repeated or untested values. The figure bounds coincidence only. It does not say why the values equal the generator's output.

Computed by `rngdetect` from `claims.csv` and `compare.csv`; the per-group numbers are in `chance.json`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | brainsci-3911787-supplementary.pdf, p. 5, Table S2 Standard Deviation | `np.random.seed(42)`, then `1.5 + 1.3 * np.random.random_sample(45)` | `rng(42)`, then `1.5 + 1.3 * rand(45, 1)` | 37–44 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| File | What it is |
|---|---|
| `README.md` | This description |
| `recipe.md` | The plain recipe, stream positions and what is not reproduced |
| `replay.py` | Regenerates Tables S2 and S3 from seed 42, compares every cell, writes `compare.csv` |
| `checks.py` | Consistency checks on the published numbers, no generator |
| `make_overlays.py` | Reads Figure 4 from the article PDF and draws the Table S2 values on it; writes the two CSVs below and `overlays/figure_4_overlay.png` |
| `figure4_measured.csv`, `figure_comparison.csv` | Figure 4 dots and CI ends as read from the image, and the per-panel comparison with Table S2 |
| `overlays/figure_4_overlay.png` | Figure 4 as published, and with the Table S2 values drawn on top |
| `table_s2.csv` | Transcription of supplementary Table S2 |
| `table_s3.csv` | Transcription of supplementary Table S3 |
| `compare.csv` | Published, generated and difference for every cell |
| `claims.csv` | Which cells are counted, derived or not counted |
| `chance.json` | Score of the counted cells |
| `extension_search.md`, `extension_search.json` | Follow-up search on the same stream |
| `requirements.txt` | Python dependency (NumPy) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "Open Access funding (APC) provided by the Open Access Publishing Fund of Philipps-Universität Marburg."
