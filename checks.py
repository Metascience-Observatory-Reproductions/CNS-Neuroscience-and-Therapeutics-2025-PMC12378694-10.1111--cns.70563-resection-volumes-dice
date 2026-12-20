"""Consistency checks on Supplementary Tables S1, S2 and S4 and on Table 1 of Hu et al. 2025
(doi:10.1111/cns.70563). Needs no random-number generator except where stated.
"""

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.reader(open(HERE / name, encoding='utf-8')))
    return rows[0], np.array([[float(x) for x in r] for r in rows[1:]])


_, s1 = load('table_S1_excluded_contacts.csv')
s4_head, s4 = load('table_S4_contacts.csv')
_, s2 = load('table_S2_dice.csv')
pat = s2[:, 0].astype(int)
r1, r2, dice = s2[:, 1], s2[:, 2], s2[:, 3]
n_obs = 0


def obs(text):
    global n_obs
    n_obs += 1
    print(f'{n_obs}. {text}')


# 1. Reported Dice summary
obs(f'Table S2 Dice Coefficient: n = {len(dice)}, mean = {dice.mean():.3f}, SD = {dice.std(ddof=1):.3f}. '
    'Methods (Electrode Localization): "a mean Dice score of 0.82 ± 0.08 across all patients".')

# 2. Table 1 resection volume vs Table S2
obs(f'Table S2 Rater 1 Volume: mean {r1.mean():.2f}, SD {r1.std(ddof=1):.2f}; Rater 2 Volume: mean {r2.mean():.2f}, '
    f'SD {r2.std(ddof=1):.2f}; mean of the two raters: mean {((r1 + r2) / 2).mean():.2f}, SD {((r1 + r2) / 2).std(ddof=1):.2f}. '
    'Table 1 reports "Resection volume (cm3)" 17.08 ± 4.19 for ALL (n = 56): none of these matches it.')

# 3. Table 1 overall means outside the subgroup means
for name, allm, sf, nsf in [('No. of electrodes', 11.96, 12.27, 12.12), ('Resection volume (cm3)', 17.08, 17.65, 17.36)]:
    obs(f'Table 1 "{name}": ALL (n = 56) mean {allm} lies outside the SF (n = 30) mean {sf} and the nSF (n = 26) mean {nsf}; '
        f'a mean over all 56 patients must lie between the two subgroup means '
        f'(the weighted mean of the subgroup means is {(30 * sf + 26 * nsf) / 56:.2f}).')

# 4. Dice above its geometric maximum
dmax = 2 * np.minimum(r1, r2) / (r1 + r2)
over = np.where(dice > dmax + 0.005)[0]
obs(f'Dice = 2|A∩B|/(|A|+|B|) cannot exceed 2·min(V1, V2)/(V1 + V2). {len(over)} of 56 rows exceed that bound by more '
    f'than the rounding step: patients {", ".join(str(p) for p in pat[over])} '
    f'(e.g. patient {pat[over[0]]}: volumes {r1[over[0]]} and {r2[over[0]]} allow at most {dmax[over[0]]:.3f}, printed {dice[over[0]]}).')

# 5. Identical rows
seen = {}
for i in range(56):
    seen.setdefault((r1[i], r2[i], dice[i]), []).append(int(pat[i]))
dups = [v for v in seen.values() if len(v) > 1]
u = np.random.RandomState(42).random_sample(56)   # generator used only to show the draws behind the duplicates
for d in dups:
    i, j = d[0] - 1, d[1] - 1
    obs(f'Patients {d[0]} and {d[1]} have identical rows ({r1[i]}, {r2[i]}, {dice[i]}); their seed-42 draws are '
        f'{u[i]:.6f} and {u[j]:.6f}, equal to 3 decimals, so all three columns coincide.')

# 6. Columns are monotone functions of one another
rank = lambda x: np.argsort(np.argsort(x, kind='stable'), kind='stable')
order = np.argsort(r1, kind='stable')
obs(f'Sorted by Rater 1 Volume, Rater 2 Volume never decreases ({int(np.all(np.diff(r2[order]) >= 0))} = yes) and Dice never '
    f'decreases ({int(np.all(np.diff(dice[order]) >= 0))} = yes). Pearson r(Rater 1, Dice) = {np.corrcoef(r1, dice)[0, 1]:.4f}.')

# 7. Rater 2 / Rater 1 is a two-decimal number
ratio = r2 / r1
obs(f'Rater 2 / Rater 1 lies within {np.abs(ratio - np.round(ratio, 2)).max():.5f} of a two-decimal number in all 56 rows '
    f'(range {np.round(ratio, 2).min():.2f}-{np.round(ratio, 2).max():.2f}), and those two-decimal ratios equal '
    f'round(0.80 + 0.04 × (Rater 1 − 10), 2) in {int(np.sum(np.round(ratio, 2) == np.round(0.80 + 0.04 * (r1 - 10), 2)))} of 56 rows.')

# 8. Rater 2 uses the printed Rater 1
ug = np.round(0.80 + 0.40 * u, 2)
from_unrounded = int(np.sum(np.round((10 + 10 * u) * ug, 2) == r2))
from_printed = int(np.sum(np.round(r1 * ug, 2) == r2))
obs(f'Rater 2 = round(Rater 1 × ratio, 2) reproduces {from_printed} of 56 cells with Rater 1 as printed (2 decimals) and '
    f'{from_unrounded} of 56 with the unrounded draw 10 + 10u.')

# 9. Table S1 internal arithmetic and Table 1
prop_ok = int(np.sum(np.round(s1[:, 3] / s1[:, 2] * 100, 2) == s1[:, 4]))
obs(f'Table S1: "Proportation of discarded contacts (%)" = discarded / contacts × 100 to 2 decimals in {prop_ok} of 56 rows. '
    f'"Number of electrodes": mean {s1[:, 1].mean():.2f}, SD {s1[:, 1].std(ddof=1):.2f}, matching Table 1 "11.96 ± 2.00" (ALL).')

kept = s1[:, 2] - s1[:, 3]
rows4 = s4[:, 1:].sum(1)
bad = np.where(rows4 != kept)[0]
obs(f'Table S4 row sums (contacts per region) equal Table S1 contacts minus discarded contacts in {56 - len(bad)} of 56 rows; '
    + '; '.join(f'patient {int(s4[i, 0])}: {int(rows4[i])} vs {int(kept[i])}' for i in bad) + '.')

# 10. Saved screen of the other tables
for name in ['S1', 'S4', 'S2']:
    for p in sorted((HERE / 'screen' / f'out_{name}').glob('*.json')):
        d = json.load(open(p))
        hits = '; '.join(f'{h["family"]}: {h["generator"]} seed {h["seed"]} positions {h["offset"]}-{h["offset"] + h["n"] - 1}'
                         for h in d['hits']) or 'no hit'
        obs(f'rngdetect screen of Table {name} ({d["n_sequences"]} sequences, every generator and seed of the main index): {hits}.')
