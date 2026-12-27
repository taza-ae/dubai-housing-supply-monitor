"""Aggregate a public Dubai Land Department Projects export in memory."""
import argparse
import csv
from datetime import date, datetime, timedelta, timezone
import gzip
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
import sys
from collections import defaultdict
from statistics import median

sys.dont_write_bytecode = True
import build as b

FIELDS = {'project_id', 'project_status', 'completion_date', 'cancellation_date',
          'no_of_units', 'no_of_villas', 'project_description_en',
          'project_description_ar', 'load_timestamp'}
STATUS = {'FINISHED', 'ACTIVE', 'PENDING', 'FRIEZED', 'NOT_STARTED', 'CONDITIONAL_ACTIVATING'}
HOUSING = re.compile(r'\b(?:residential|residences?|apartments?|flats?|villas?|town[ -]?houses?|homes?|housing)\b|سكني|شقق|فيلا|فلل|تاون هاوس')
OTHER = re.compile(r'\b(?:commercial|retails?|shops?|offices?|hotel\w*|hospitality|serviced|business|industrial|warehouses?|showrooms?|restaurants?|mall|clinics?)\b|تجاري|محلات|مكاتب|فندق|صناعي|مستودع|مطاعم|عيادات')


def read_export(path):
    raw = path.read_bytes()
    csv_text = gzip.decompress(raw).decode('utf-8-sig')
    rows = csv.DictReader(StringIO(csv_text, newline=''), strict=True)
    header = rows.fieldnames or []
    b.require(FIELDS <= set(header) and len(header) == len(set(header)), 'check Projects schema')
    loads, ids = set(), set()
    months = defaultdict(list)
    last_day = defaultdict(int)
    missing_text = defaultdict(int)
    finished = undated = 0
    last = date.min
    for row in rows:
        b.require(None not in row and None not in row.values(), 'broken CSV row')
        pid = row['project_id'].strip()
        b.require(pid and pid not in ids, 'duplicate or missing project ID')
        ids.add(pid)
        loads.add(row['load_timestamp'])
        status = row['project_status']
        b.require(status in STATUS, 'unknown project status')
        for field in ('no_of_units', 'no_of_villas'):
            b.require(re.fullmatch('[0-9]+', row[field]), 'invalid declared count')
        done = row['completion_date']
        if done:
            done = date.fromisoformat(done)
        cancelled = row['cancellation_date']
        if cancelled:
            date.fromisoformat(cancelled)
        if status != 'FINISHED':
            continue
        finished += 1
        if not done:
            undated += 1
            continue
        last = max(last, done)
        period = done.isoformat()[:7]
        if period < b.START:
            continue
        last_day[period] = max(last_day[period], done.day)
        villas = int(row['no_of_villas'])
        total = int(row['no_of_units']) + villas
        text = (row['project_description_en'] + ' ' + row['project_description_ar']).strip().lower()
        missing_text[period] += int(not text)
        cue = villas > 0 or HOUSING.search(text)
        months[period].append((1, total, villas, total if cue else 0,
                               total if cue and not OTHER.search(text) else 0,
                               0 if cancelled else total, int(total > 0)))
    b.require(len(loads) == 1, 'expected one register load')
    stamp = loads.pop()
    b.require(re.fullmatch(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}(?:\.\d{1,6})?', stamp),
              'check register timestamp')
    edition = datetime.fromisoformat(stamp).date()
    b.require(last <= edition <= datetime.now(timezone(timedelta(hours=4))).date(), 'check dates')
    b.require(undated * 50 < finished, 'missing completion dates')
    end = b.shift(edition.isoformat()[:7], -1)
    b.require(last_day[end] >= 21, 'no late-month completions in ' + end)
    periods = b.range_to(end)
    bins = []
    for m in periods:
        items = months[m]
        b.require(len(items) >= 3, 'too few projects in ' + m)
        b.require(missing_text[m] <= .2 * len(items), 'incomplete project descriptions in ' + m)
        bins.append(list(map(sum, zip(*items))))
    table = []
    for i, m in enumerate(periods):
        if i >= 2:
            totals = list(map(sum, zip(*bins[i-2:i+1])))
        else:
            totals = [None] * len(b.FIELDS)
        table.append(dict(zip(b.COLUMNS, [m] + bins[i][:2] + totals)))
    return dict(load_timestamp=stamp, sha256_gzip=sha256(raw).hexdigest(), projects=len(ids),
                finished=finished, undated=undated, months=table)


def compare(old, new):
    a, z = old['months'], new['months']
    before, after = (datetime.fromisoformat(o['load_timestamp']) for o in (old,new))
    b.require(after >= before and len(z) >= len(a), 'stale export')
    b.require(after != before or old == new,
              'same load differs from bundled source')
    b.require(new['projects'] >= old['projects'] * .98 and new['finished'] >= old['finished'] * .98,
              'register shrinkage needs review')
    for key in ('monthly_units', 'monthly_projects'):
        b.require(sum(r[key] for r in z[:len(a)]) >= .97 * sum(r[key] for r in a),
                  'historical drop needs review')
        for i, r in enumerate(z):
            if i < len(a):
                b.require(a[i][key] * .6 <= r[key] <= a[i][key] * 2, 'large revision in ' + r['month'])
            else:
                reference = median(x[key] for x in z[i-12:i])
                b.require(.2 * reference <= r[key] <= 8 * reference,
                          'possible partial month or outlier ' + r['month'])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--projects-csv', type=Path, help='DLD Projects full CSV.GZ from Dubai Data, 467654')
    path = ap.parse_args().projects_csv
    old = b.read()
    current = b.outputs(old)
    if not path:
        b.write(current, True)
        print('Local check OK through ' + old['months'][-1]['month'] +
              '. Download Projects (467654) from https://data.dubai/en/l/467654 and use --projects-csv PATH.csv.gz.')
        return
    new = read_export(path)
    compare(old, new)
    files = b.outputs(new)
    if new == old:
        action = 'Unchanged'
    else:
        action = 'Updated'
    b.write(dict(files, **b.input_files(new)), False)
    b.write(b.outputs(b.read()), True)
    print(action + ' DLD load ' + new['load_timestamp'][:10] + ' through ' + new['months'][-1]['month'])


if __name__ == '__main__':
    try:
        main()
    except b.Invalid as e:
        sys.exit('Refresh stopped: ' + str(e))
    except Exception as e:
        sys.exit('Refresh stopped: check the full Projects .csv.gz and local release (' + type(e).__name__ + ')')
