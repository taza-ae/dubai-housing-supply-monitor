"""Taza Housing Supply Monitor. Deterministic offline rebuild."""
import argparse
import csv
from datetime import datetime
from hashlib import sha256
from html import escape
from io import StringIO
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
START = '2022-01'
FIELDS = ['projects', 'project_units', 'villas', 'housing_cue', 'narrow_cue', 'no_cancel', 'positive_projects']
COLUMNS = ['month', 'monthly_projects', 'monthly_units'] + FIELDS
DICT = dict(zip(COLUMNS, [
    'Last calendar month in the window, YYYY-MM',
    'Projects marked FINISHED with completion date in this month alone',
    'Declared units plus villas in this month alone, including non-residential',
    'Finished projects over three months, including zero counts',
    'Declared units plus villas over three months, including non-residential',
    'Villa field alone over three months, included in project_units',
    'Three-month units plus villas in projects with a housing cue',
    'Three-month housing cue total excluding projects with a second use cue',
    'Three-month units plus villas excluding projects with a cancellation date',
    'Three-month projects declaring at least one unit or villa'
]))
DICT.update(units_per_project='Three-month project units divided by all finished projects',
            prior_3m_pct='Percentage change from the preceding disjoint three months',
            year_ago_pct='Percentage change from the same three months one year earlier',
            units_12m='Project units in the twelve months ending this month')


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def shift(m, n):
    y, a = divmod(int(m[:4])*12 + int(m[5:]) - 1 + n, 12)
    return f'{y:04d}-{a+1:02d}'


def range_to(last):
    months = []
    m = START
    while m <= last:
        months.append(m)
        m = shift(m, 1)
    return months


def encode(o):
    return json.dumps(o, ensure_ascii=False, indent=2, allow_nan=False) + '\n'


def input_files(obj):
    raw = encode(obj)
    return {'inputs/aggregate.json': raw, 'inputs/aggregate.sha256': sha256(raw.encode()).hexdigest()+'\n'}


def read():
    x = json.loads((ROOT/'inputs/aggregate.json').read_bytes())
    write(input_files(x), True)
    return x


def write(files, check):
    for name, content in files.items():
        p = ROOT/name
        raw = content.encode('utf-8')
        if check:
            require(p.is_file() and p.read_bytes() == raw, 'mismatch in ' + name)
        elif not p.is_file() or p.read_bytes() != raw:
            tmp = p.with_suffix(p.suffix + '.tmp')
            tmp.write_bytes(raw)
            tmp.replace(p)


def csv_text(rows):
    out = StringIO()
    writer = csv.DictWriter(out, rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def change(a, b):
    return round((a-b)*100/b, 3) if b else None


def calculate(x):
    t = datetime.fromisoformat(x['load_timestamp'])
    require(re.fullmatch('[a-f0-9]{64}', x['sha256_gzip']), 'missing upstream digest')
    require(0 <= x['undated'] < x['finished'] <= x['projects'], 'bad project counts')
    rows = x['months']
    months = range_to(shift(t.date().isoformat()[:7], -1))
    require([r['month'] for r in rows] == months and len(months) >= 48, 'calendar gap or partial load')
    require(sum(r['monthly_projects'] for r in rows) <= x['finished'] - x['undated'], 'invalid coverage')
    data = []
    for i, r in enumerate(rows):
        require(list(r) == COLUMNS, 'schema changed')
        require(all(type(r[k]) is int and r[k] >= 0 for k in COLUMNS[1:3 if i < 2 else None]),
                'invalid measurement')
        require(r['monthly_projects'] >= 3 and r['monthly_units'] > 0, 'thin month')
        if i < 2:
            require(all(r[k] is None for k in FIELDS), 'invalid first periods')
            continue
        for k in ('projects', 'units'):
            require(sum(x['monthly_'+k] for x in rows[i-2:i+1]) == r['projects' if k=='projects' else 'project_units'],
                    'three-month sum mismatch')
        u = r['project_units']
        require(max(r['narrow_cue'], r['villas']) <= r['housing_cue'] <= u and
                r['no_cancel'] <= u and 0 < r['positive_projects'] <= r['projects'], 'invalid subset')
        data.append(dict(r, units_per_project=round(u/r['projects'], 3),
                         prior_3m_pct=change(u, rows[i-3]['project_units']) if i>=5 else None,
                         year_ago_pct=change(u, rows[i-12]['project_units']) if i>=14 else None,
                         units_12m=sum(v['monthly_units'] for v in rows[i-11:i+1]) if i>=11 else None))
    return data


GROUPS = dict(project_units='All project units', housing_cue='Housing cue',
              narrow_cue='Housing cue only', villas='Villa field', no_cancel='No cancellation date')


def totals(rows):
    results = []
    for span in (3, 6, 12):
        for field in GROUPS:
            now, year, prev = [sum(rows[-1-i-offset][field] for i in range(0, span, 3))
                               for offset in (0, 12, span)]
            results.append(dict(end_month=rows[-1]['month'], months=span, measure=field,
                                units=now, year_ago=year, year_ago_pct=change(now, year),
                                previous=prev, previous_pct=change(now, prev)))
    return results


def signed(n):
    return 'n/a' if n is None else f'{n:+.1f}%'.replace('-', '−')


NAVY, TEAL, ORANGE = '#10284c', '#087b74', '#d55729'
MUTED, GRID = '#496279', '#dee9ed'


def label(x, y, text, size=21, color=NAVY, weight=400, anchor='start'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def rect(x, y, w, h, color):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{color}"/>'


def chart(tag, title, sub, marks, note, edition):
    return '\n'.join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 660" role="img" '
        'font-family="Helvetica Neue, Arial, sans-serif">',
        '<title>'+escape(title+' · Project units including non-residential')+'</title>',
        '<desc>'+escape(sub+' '+note)+'</desc>', rect(0,0,1160,660,'white'),
        rect(42,30,24,6,ORANGE),
        label(82,40,tag+'    /    DUBAI    ·    PROJECT UNITS INCLUDING NON-RESIDENTIAL',18,TEAL,700),
        label(42,97,title,39,NAVY,700), label(42,136,sub,23,MUTED),
        *marks, label(42,570,note,20,MUTED), rect(42,595,1076,2,GRID),
        label(42,633,'Taza · taza.ae',22,NAVY,700),
        label(1118,633,'Dubai Land Department · Projects register · '+edition,19,MUTED,400,'end'),
        '</svg>',''])


def charts(rows, windows, edition):
    r = rows[-1]
    m = r['month']
    a = []
    peak = max(x['project_units'] for x in rows)
    tick = math.ceil(peak/5000)*1000
    def y(v):
        return 495 - 310*v/(5*tick)
    for v in range(0, 5*tick+1, tick):
        a.extend([rect(133,y(v),957,1.5,GRID),label(117,y(v)+7,f'{v:,}',19,MUTED,400,'end')])
    points = []
    for i, row in enumerate(rows):
        x = 133 + i*957/(len(rows)-1)
        points.append(f'{x:.1f},{y(row["project_units"]):.1f}')
        if row['month'].endswith('-01') and i < len(rows)-3:
            a.append(label(x,529,row['month'][:4],19,MUTED,500,'middle'))
    a.append('<polygon points="133,495 '+' '.join(points)+' 1090,495" fill="#def2ee" opacity=".6"/>')
    a.append('<polyline points="'+' '.join(points)+'" stroke="'+TEAL+
             '" fill="none" stroke-width="5" stroke-linejoin="round"/>')
    for i in (-13,-1):
        x, yy = points[i].split(',')
        a.append(f'<circle cx="{x}" cy="{yy}" r="9" fill="{ORANGE}" stroke="white" stroke-width="3"/>')
    trend = chart('01', 'Three months of completions in each reading',
                  f'{rows[0]["month"]} to {m}    /    {r["project_units"]:,} units in the latest window, {signed(r["year_ago_pct"])} year on year',
                  a,'Dots mark windows ending '+shift(m,-12)+' and '+m+'. Register dates do not establish handover dates.',edition)
    a = []
    peak = max(x['monthly_units'] for x in rows[-3:]+rows[-15:-12])
    for j in range(3):
        for k, period in enumerate([rows[j-15], rows[j-3]]):
            v = period['monthly_units']
            x = 148 + j*354 + k*128
            h = 270*v/peak
            c = NAVY if k == 0 else TEAL
            a.extend([rect(x-55,492-h,110,h,c), label(x,478-h,f'{v:,}',24,c,700,'middle'),
                      label(x,526,period['month'],21,MUTED,500,'middle')])
    a.append(rect(55,492,1050,2,GRID))
    diff = r['project_units'] - rows[-13]['project_units']
    pairs = chart('02','Which month moved the three-month total?',
                  'Single months by register completion date    /    Same months one year apart',
                  a, f'Change across all three pairs combined    {diff:+,} units. Each project contributes its full declared count.',edition)
    a = []
    for i in range(3):
        x = 275+285*i
        a.append(label(x+135,198,str(3*2**i)+' months',23,NAVY,700,'middle'))
        for j, name in enumerate(GROUPS.values()):
            y0 = 216+63*j
            if i == 0:
                a.append(label(42,y0+34,name,21,NAVY,700 if j==0 else 400))
            val = windows[i*len(GROUPS)+j]['year_ago_pct']
            c = (TEAL if val >= 0 else ORANGE) if val is not None else MUTED
            a.extend([rect(x,y0,267,50, '#eff6f6' if j else '#e3efef'),
                      rect(x,y0,6,50,c),label(x+135,y0+34,signed(val),25,c,700,'middle')])
    scope = chart('03','Does the choice of projects change the result?',
                  f'Year-on-year change through {m}    /    Each column uses the same end month',
                  a,'Housing cues come from project descriptions or declared villas. A cue cannot identify the use of a unit.',edition)
    return {'chart.svg':trend, 'months.svg':pairs, 'scope.svg':scope}


def outputs(x):
    d = calculate(x)
    w = totals(d)
    r = d[-1]
    m, v = r['month'], r['project_units']
    edition = x['load_timestamp'][:10]
    old = d[-13]['project_units']
    start = shift(m,-2)
    year = signed(r['year_ago_pct'])
    meta = dict(key='supply', title='Taza Housing Supply Monitor',
                period=f'{d[0]["month"]} to {m} · register loaded {edition}',
                summary=f'Dubai’s register shows {v:,} project units with completion dates from {start} through {m}, against {old:,} one year earlier ({year}). The total includes declared villas and non-residential units.',
                context=f'Over the twelve months ending {m}, the same register shows {r["units_12m"]:,} project units ({signed(w[10]["year_ago_pct"])} year on year).',
                limitations='Declared units include non-residential space. Register completion dates do not establish handover, occupancy or net housing supply. Historical entries can change.',
                method='Sum declared units and villas for projects marked FINISHED by completion date over three full calendar months. Move the window forward one month per reading. Description filters are sensitivity checks.',
                provider='Dubai Land Department · Projects via Dubai Data',
                summary_ar=f'بلغ مجموع الوحدات والفلل في المشاريع المسجّلة كمكتملة في دبي خلال الأشهر الثلاثة المنتهية في {m} نحو {v:,}، ويشمل العدد وحدات غير سكنية ولا يثبت تسليم المفاتيح.',
                license='Dubai Open Data Licence',
                terms='The tables adapt the [Dubai Land Department](https://dubailand.gov.ae/en/open-data/real-estate-data/) [Real Estate Projects register, dataset 467654 on Dubai Data](https://data.dubai/en/l/467654), under the Dubai Open Data Licence. Credit Dubai Land Department as source and Taza for the monthly aggregation and description filters. Retain the source, register edition and licence when adapting the data. The release contains city totals only.',
                question='How does Dubai’s project unit total change with the time window and project mix?',
                category='Housing supply', hero=['Housing Supply Monitor','Project units incl. non-residential',
                f'{v:,}',year,'3-month total','Year on year','DLD · Completion dates, no handover data','Dubai Land Department · '+m],
                dictionary=DICT, keywords=['Dubai Land Department','project completions','villas','housing supply','Dubai real estate'],
                latest_period=m, latest_value=v, unit='project units in 3 months',
                base='Declared units plus villas, including non-residential units, by DLD completion date',
                frequency='monthly', signal='Rolling three-month total incl. non-residential units',
                trend=[[t['month'],t['project_units']] for t in d])
    controls = [
        ['end','Window ending',[z['month'] for z in d[21:][::-1]],m],
        ['span','Window length',[[str(n),str(n)+' months'] for n in (3,6,12)],'3'],
        ['measure','Count',list(GROUPS.items()),'project_units'],
        ['base','Compare against',[['year','One year ago'],['previous','Previous window']],'year']]
    return dict({'data.csv':csv_text(d), 'records.json':encode(d), 'windows.csv':csv_text(w),
                 'meta.json':encode(meta), 'controls.json':encode(controls)}, **charts(d,w,edition))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    check = parser.parse_args().check
    files = outputs(read())
    write(files, check)
    print('Verified' if check else 'Built', len(files), 'outputs and checked the aggregate snapshot.')
