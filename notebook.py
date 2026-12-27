"""Why do the latest three- and twelve-month readings differ?"""
import csv

with open('data.csv', encoding='utf-8') as stream:
    rows = list(csv.DictReader(stream))


def window(n, lag=0):
    end = len(rows) - lag
    return rows[end-n:end]


def count(rows):
    return sum(int(row['monthly_units']) for row in rows)


for n in (3, 6, 12):
    now, old = window(n), window(n, 12)
    current, previous = count(now), count(old)
    print(now[0]['month'], 'to', now[-1]['month'], f'{current:,} vs {previous:,}',
          f'({100*(current-previous)/previous:+.1f}%)')
    # Reassemble the total from disjoint three-month blocks.
    assert current == sum(int(r['project_units']) for r in now[2::3])
    if n == 12:
        assert current == int(now[-1]['units_12m'])

# Compare each month in the latest three, then drop its matched pair.
a, b = window(3), window(3, 12)
gap = count(a) - count(b)
differences = []
for x, y in zip(a, b):
    diff = int(x['monthly_units']) - int(y['monthly_units'])
    differences.append(diff)
    print(x['month'], f'gap {diff:+,}', f'without this pair {gap-diff:+,}')
assert sum(differences) == gap
assert round(100*gap/count(b), 3) == float(a[-1]['year_ago_pct'])
# The launch result in the first edition.
if rows[-1]['month'] == '2026-11' and count(a) == 11541 and count(b) == 16494:
    assert gap == -4953 and gap - differences[1] == 700
