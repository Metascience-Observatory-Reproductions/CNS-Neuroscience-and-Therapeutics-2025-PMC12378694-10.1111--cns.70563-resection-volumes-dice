# Reproducing data in "Effective Connectivity Predicts Surgical Outcomes in Temporal Lobe Epilepsy: A SEEG Study" with a random number generator

**Summary**

- All 168 cells of Supplementary Table S2 ("The Dice Coefficient of two raters": 56 patients × Rater 1 volume, Rater 2 volume, Dice coefficient) are reproduced exactly as printed (two decimals, trailing zeros dropped).
- The recipe uses NumPy's `np.random.seed(42)` and one uniform draw `u` per patient, in patient order: Rater 1 = 10 + 10u, Rater 2 = Rater 1 × round(0.80 + 0.40u, 2), Dice = 0.70 + 0.25u, each rounded to 2 decimals.
- The paper presents the table as the inter-rater check of manually drawn resection masks ("two experienced neurosurgeons independently performed the delineation for each patient", Methods) and reports its mean Dice, 0.82 ± 0.08, which the table's Dice column gives (0.822 ± 0.076). It does not say that any value was simulated.
- Because all three columns are functions of the same draw, they rise together. 7 of the 56 Dice values are larger than any two masks of the printed volumes could give.

## Paper

Xu Hu, Yuan Yao, Baotian Zhao, Xiu Wang, Zilin Li, Wenhan Hu, Chao Zhang, Kai Zhang. "Effective Connectivity Predicts Surgical Outcomes in Temporal Lobe Epilepsy: A SEEG Study". *CNS Neuroscience & Therapeutics* 31(8): e70563 (2025). DOI: [10.1111/cns.70563](https://doi.org/10.1111/cns.70563). Europe PMC: [PMC12378694](https://europepmc.org/article/PMC/PMC12378694).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at [https://doi.org/10.1111/cns.70563](https://doi.org/10.1111/cns.70563) (or [Europe PMC PMC12378694](https://europepmc.org/article/PMC/PMC12378694)) and download its supporting information file `CNS-31-e70563-s001.docx` (section "Supporting information"). The values are its second table, "Table S2 The Dice Coefficient of two raters": columns "Rater 1 Volume (cm3)", "Rater 2 Volume (cm3)" and "Dice Coefficient" for patients 1-56. `table_S2_dice.csv` in this repository is a transcription of that table, every row and column; `table_S1_excluded_contacts.csv` and `table_S4_contacts.csv` transcribe Tables S1 and S4 of the same file.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/CNS-Neuroscience-and-Therapeutics-2025-PMC12378694-10.1111--cns.70563-resection-volumes-dice.git
   cd CNS-Neuroscience-and-Therapeutics-2025-PMC12378694-10.1111--cns.70563-resection-volumes-dice
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` sets), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Rater 1 Volume (cm3): 56 of 56 reproduced at 2 decimals
   Rater 2 Volume (cm3): 56 of 56 reproduced at 2 decimals
   Dice Coefficient: 56 of 56 reproduced at 2 decimals
   168 of 168 cells of Table S2 reproduced from NumPy seed 42 (stream positions 0-55).
   ```
   Success is the last line `168 of 168 ...` and exit status 0. It writes `compare.csv`, with the published value, the generated value before rounding and their difference for every cell.
5. **Check it by hand, without this repository's code.** In a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   u = np.random.random_sample(56)
   for i in range(4):
       r1 = round(10 + 10 * u[i], 2)
       print(i + 1, r1, round(r1 * round(0.8 + 0.4 * u[i], 2), 2), round(0.7 + 0.25 * u[i], 2))
   ```
   prints
   ```
   1 13.75 13.06 0.79
   2 19.51 23.02 0.94
   3 17.32 18.88 0.88
   4 15.99 16.63 0.85
   ```
   These are the first four rows of Table S2 (patients 1-4: Rater 1 Volume 13.75, 19.51, 17.32, 15.99; Rater 2 Volume 13.06, 23.02, 18.88, 16.63; Dice Coefficient 0.79, 0.94, 0.88, 0.85).

## Table

Supplementary Table S2 lists, for each of the 56 patients, a resection volume from each of two raters and the Dice coefficient between their masks. The paper describes the measurement in the Methods (section 2.3, Electrode Localization):

> "Postresection CT was further co‐registered with post‐SEEG CT, and patients' binary resection masks were manually created using VOI tools in MRIcron based on postresection CT scan results. To ensure segmentation reliability, two experienced neurosurgeons independently performed the delineation for each patient. Inter‐rater agreement was assessed using the dice similarity coefficient, yielding a mean Dice score of 0.82 ± 0.08 across all patients, indicating good consistency between raters."

The Supporting information list gives the caption "Table S2: The Dice Coefficient of two raters." Table 1 ("Demographic information") reports "Resection volume (cm3)" as 17.08 ± 4.19 for all 56 patients. The Data Availability Statement reads: "The data that support the findings of this study are available on request from the corresponding author. The data are not publicly available due to privacy or ethical restrictions."

The Methods name MATLAB 2021a ("custom MATLAB scripts") and "R software 4.3.0" for the analyses; Python or NumPy is not mentioned. No sentence in the article or in the supplementary file mentions simulated, random or example values.

## Finding

```python
import numpy as np

N_PATIENTS = 56
np.random.seed(42)

# One uniform draw per patient, in patient order (stream positions 0-55)
u = np.random.random_sample(N_PATIENTS)

# Column "Rater 1 Volume (cm3)": uniform between 10 and 20, 2 decimals
rater1 = np.round(10 + 10 * u, 2)

# Column "Rater 2 Volume (cm3)": Rater 1 (as printed) times a ratio from 0.80 to 1.20 (2 decimals)
ratio = np.round(0.80 + 0.40 * u, 2)
rater2 = np.round(rater1 * ratio, 2)

# Column "Dice Coefficient": from 0.70 to 0.95, 2 decimals
dice = np.round(0.70 + 0.25 * u, 2)

print("Patients,Rater 1 Volume (cm3),Rater 2 Volume (cm3),Dice Coefficient")
for i in range(N_PATIENTS):
    print(f"{i + 1},{rater1[i]:g},{rater2[i]:g},{dice[i]:g}")
```

Its output is identical, row for row, to `table_S2_dice.csv`.

- **Rater 1 Volume (cm3):** uniform on [10, 20), `10 + 10u` (the same numbers as `np.random.uniform(10, 20, 56)`), stream positions 0-55 of seed 42, one per patient in table order. 56 of 56 reproduced.
- **Rater 2 Volume (cm3):** derived, not drawn. It is the printed (rounded) Rater 1 volume times a ratio `round(0.80 + 0.40u, 2)`, rounded to 2 decimals, so it runs from 0.81 to 1.19 times Rater 1. With the unrounded Rater 1 value only 48 of 56 cells come out right; with the printed value all 56 do. 56 of 56 reproduced.
- **Dice Coefficient:** derived from the same draw, `0.70 + 0.25u`, rounded to 2 decimals. 56 of 56 reproduced. The same values follow from `0.70 + 0.025 × (Rater 1 − 10)`.
- No second draw is used: all three columns come from the same 56 numbers, and stream positions after 55 are not used by this table.
- The paper does not say that any of these values were simulated.

Run and check it as described under "How to reproduce".

## Published vs generated values

Generated values are rounded to 2 decimals as printed; `compare.csv` has every row, with the unrounded value and the difference.

<table>
<tr><th rowspan="2">Patients</th><th colspan="2">Rater 1 Volume (cm3)</th><th colspan="2">Rater 2 Volume (cm3)</th><th colspan="2">Dice Coefficient</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>13.75</td><td>13.75</td><td>13.06</td><td>13.06</td><td>0.79</td><td>0.79</td></tr>
<tr><td>2</td><td>19.51</td><td>19.51</td><td>23.02</td><td>23.02</td><td>0.94</td><td>0.94</td></tr>
<tr><td>3</td><td>17.32</td><td>17.32</td><td>18.88</td><td>18.88</td><td>0.88</td><td>0.88</td></tr>
<tr><td>4</td><td>15.99</td><td>15.99</td><td>16.63</td><td>16.63</td><td>0.85</td><td>0.85</td></tr>
<tr><td>5</td><td>11.56</td><td>11.56</td><td>9.94</td><td>9.94</td><td>0.74</td><td>0.74</td></tr>
<tr><td>6</td><td>11.56</td><td>11.56</td><td>9.94</td><td>9.94</td><td>0.74</td><td>0.74</td></tr>
<tr><td colspan="7">Patients 7-50: see <code>compare.csv</code></td></tr>
<tr><td>51</td><td>19.7</td><td>19.70</td><td>23.44</td><td>23.44</td><td>0.94</td><td>0.94</td></tr>
<tr><td>52</td><td>17.75</td><td>17.75</td><td>19.7</td><td>19.70</td><td>0.89</td><td>0.89</td></tr>
<tr><td>53</td><td>19.39</td><td>19.39</td><td>22.88</td><td>22.88</td><td>0.93</td><td>0.93</td></tr>
<tr><td>54</td><td>18.95</td><td>18.95</td><td>21.98</td><td>21.98</td><td>0.92</td><td>0.92</td></tr>
<tr><td>55</td><td>15.98</td><td>15.98</td><td>16.62</td><td>16.62</td><td>0.85</td><td>0.85</td></tr>
<tr><td>56</td><td>19.22</td><td>19.22</td><td>22.49</td><td>22.49</td><td>0.93</td><td>0.93</td></tr>
</table>

## Supporting observations

`python checks.py` prints these, numbered as here:

1. **The reported inter-rater statistic comes from this table.** The Dice column has n = 56, mean 0.822 and SD 0.076, which is the Methods' "mean Dice score of 0.82 ± 0.08 across all patients".
2. **Table S2 volumes do not match Table 1.** Rater 1 volumes average 14.89 (SD 3.03), Rater 2 volumes 15.19 (SD 4.89), their per-patient mean 15.04 (SD 3.96); Table 1 reports "Resection volume (cm3)" 17.08 ± 4.19 for the same 56 patients.
3. and 4. **Table 1 overall means lie outside the subgroup means.** "No. of electrodes": ALL 11.96, SF (n = 30) 12.27, nSF (n = 26) 12.12. "Resection volume (cm3)": ALL 17.08, SF 17.65, nSF 17.36. A mean over all 56 patients must lie between the two subgroup means (weighted: 12.20 and 17.52).
5. **Dice values above what the volumes allow.** A Dice coefficient cannot exceed 2·min(V1, V2)/(V1 + V2). Patients 2, 12, 34, 35, 51, 53 and 56 exceed that bound by more than the rounding step; patient 2's volumes, 19.51 and 23.02, allow at most 0.917, and the table prints 0.94.
6. and 7. **Identical rows.** Patients 5 and 6 share the row (11.56, 9.94, 0.74), and patients 12 and 51 share (19.7, 23.44, 0.94). Their seed-42 draws agree to 3 decimals (0.156019 and 0.155995; 0.969910 and 0.969585), so all three columns coincide.
8. **The columns move together.** Sorted by Rater 1 volume, the Rater 2 volume and the Dice coefficient never decrease; Pearson r between Rater 1 volume and Dice is 0.9992.
9. **The rater ratio is a two-decimal number.** Rater 2 / Rater 1 lies within 0.00044 of a two-decimal number in every row (0.81 to 1.19), equal to round(0.80 + 0.04 × (Rater 1 − 10), 2) in 56 of 56 rows.
10. **Rater 2 uses the printed Rater 1.** The product reproduces 56 of 56 cells with Rater 1 at 2 decimals and 48 of 56 with the unrounded draw.
11. **Table S1 is internally consistent and matches Table 1.** Its percentage column equals discarded / contacts × 100 in 56 of 56 rows, and "Number of electrodes" has mean 11.96 and SD 2.01 (Table 1: "11.96 ± 2.00").
12. **Table S4 against Table S1.** The per-region contact counts of Table S4 sum to Table S1's contacts minus discarded contacts in 54 of 56 rows (patient 37: 106 vs 115; patient 53: 111 vs 117).
13. to 15. **Screens of the supplementary tables.** `rngdetect screen` against every generator and seed of its main index (outputs in `screen/`): Table S1 (4 sequences) and Table S4 (75 sequences) give no hit; Table S2 gives Rater 1 Volume and Dice Coefficient (NumPy seed 42, positions 0-55). The Rater 2 column is not a linear map of a draw, so the screen does not report it; it is reproduced only by the derived formula above.

## Not explained

- Nothing in Table S2: all 168 cells are reproduced.
- The resection volume in Table 1 (17.08 ± 4.19 cm3, with SF 17.65 ± 5.11 and nSF 17.36 ± 4.66) does not equal any summary of the Table S2 volumes, and is not reproduced here. Its overall mean lies outside its two subgroup means.
- Tables S1, S3 and S4 and Table 1 are not reproduced by any generator in the screen's index (S1 and S4 screened; S3 holds mean ± SD and p-values, not per-patient values).
- Table S4 rows for patients 37 and 53 do not add up to the contact counts of Table S1.

## Open checks

- No earlier version (preprint, thesis or conference abstract) of this work was searched for or compared.
- The per-patient values behind Table 1 and Table S3 are not published ("available on request from the corresponding author"), so the reported group statistics cannot be recomputed.
- Whether the resection masks used for the in/out-of-resection classification of contacts (and so the connectivity features and the prediction model) relate to the Table S2 volumes cannot be checked from the published material.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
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

## Technical notes

- `np.random.seed(42)` followed by `np.random.random_sample`, `np.random.rand` or `np.random.uniform(10, 20, 56)` gives the same 56 doubles; MATLAB's `rng(42); rand(56, 1)` gives them too, since both are the Mersenne Twister seeded the same way with 53-bit doubles.
- No figure of the article plots the Table S2 volumes or Dice coefficients (the figure captions describe the workflow, CCEP illustration, contact distances, CCEP group comparisons, model performance and SHAP plots), so there is no figure comparison.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | CNS-31-e70563-s001.docx [table 2], column | `np.random.seed(42)`, then `10 + 10 * np.random.random_sample(56)` | `rng(42)`, then `10 + 10 * rand(56, 1)` | 0–55 | 56 of 56 |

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

| file | contents |
|---|---|
| `table_S2_dice.csv` | Supplementary Table S2, transcribed (56 patients, 3 value columns) |
| `table_S1_excluded_contacts.csv` | Supplementary Table S1, transcribed |
| `table_S4_contacts.csv` | Supplementary Table S4, transcribed |
| `replay.py` | regenerates Table S2 with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (unrounded) and difference for every Table S2 cell |
| `checks.py` | consistency checks: reported Dice summary, Table 1, Dice bound, duplicates, Tables S1 and S4 |
| `screen/` | the screened CSVs and the `rngdetect screen` outputs for Tables S1, S2 and S4 |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was supported by Beijing Municipal Science and Technology Commission, Administrative Commission of Zhongguancun Science Park (Z231100004823035), National Natural Science Foundation of China (82271495, 82201600), Capital Medical Science and Technology Innovation Achievement Transformation Promotion Plan (YC202301JS0091), and Beijing Association for Science and Technology (BAST) Golden Bridge Project."
