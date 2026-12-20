"""Regenerate Supplementary Table S2 of Hu et al. 2025 (CNS Neuroscience & Therapeutics,
doi:10.1111/cns.70563) with NumPy and compare every cell with the published table.

Recipe (one seed, 56 draws, one draw per patient in patient order):
    np.random.seed(42); u = np.random.random_sample(56)
    Rater 1 Volume (cm3) = round(10 + 10 u, 2)
    Rater 2 Volume (cm3) = round(Rater 1 as printed * round(0.80 + 0.40 u, 2), 2)
    Dice Coefficient     = round(0.70 + 0.25 u, 2)

Writes compare.csv (published, generated = exact value before rounding, diff) and exits
non-zero unless all 168 cells are reproduced at their printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 56

# --- generate -------------------------------------------------------------------------
rs = np.random.RandomState(42)          # same stream as np.random.seed(42)
u = rs.random_sample(N)                  # stream positions 0-55
rater1 = 10 + 10 * u                     # = np.random.uniform(10, 20, 56)
rater1_printed = np.round(rater1, 2)
ratio = np.round(0.80 + 0.40 * u, 2)     # Rater 2 / Rater 1, kept to 2 decimals
rater2 = rater1_printed * ratio
dice = 0.70 + 0.25 * u

GEN = {
    'Rater 1 Volume (cm3)': rater1,
    'Rater 2 Volume (cm3)': rater2,
    'Dice Coefficient': dice,
}

# --- compare --------------------------------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'table_S2_dice.csv', encoding='utf-8')))
assert len(rows) == N
out = []
ok = {c: 0 for c in GEN}
for i, r in enumerate(rows):
    rec = {'Patients': r['Patients']}
    for col, g in GEN.items():
        pub = float(r[col])
        gen = float(g[i])
        if round(gen, 2) == pub:
            ok[col] += 1
        d = pub - gen
        rec[f'{col}_published'] = r[col]
        rec[f'{col}_generated'] = repr(gen)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

total = 0
for col, k in ok.items():
    print(f'{col}: {k} of {N} reproduced at 2 decimals')
    total += k
print(f'{total} of {3 * N} cells of Table S2 reproduced from NumPy seed 42 (stream positions 0-55).')
sys.exit(0 if total == 3 * N else 1)
