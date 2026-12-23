"""Recalculate the Exercise 9 indicators from the archived Eurostat totals."""
import csv
import math
from pathlib import Path
from statistics import fmean, pstdev

DATA = Path(__file__).resolve().parents[1] / 'data'
RAW = DATA / 'raw/eurostat/2026-12-16'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


counts = {}
for source in ['tour_occ_nin2m.csv', 'tour_occ_nim.csv']:
    for row in read(RAW / source):
        if row['c_resid'] != 'TOTAL':
            continue
        period = row['TIME_PERIOD']
        if 'month' in row:
            period += '-' + row['month'][1:]
        key = (row['geo'], period)
        assert key not in counts
        counts[key] = int(row['OBS_VALUE'])

regions = {geo for geo, _ in counts} - {'IT'}
assert len(regions) == 21 and len(counts) == 22 * 72
for geo, period in counts:
    if geo == 'IT':
        assert counts[geo, period] == sum(counts[g, period] for g in regions)

winters = read(DATA / 'processed/winter_nights.csv')
expected = {(g, y) for g in regions | {'IT'} for y in range(2020, 2025)}
for row in winters:
    g, y = row['geo'], int(row['start'])
    expected.remove((g, y))
    months = [f'{y}-{m:02d}' for m in range(7, 13)] + [f'{y+1}-{m:02d}' for m in range(1, 7)]
    year = sum(counts[g, m] for m in months)
    winter = counts[g, f'{y}-12'] + counts[g, f'{y+1}-01'] + counts[g, f'{y+1}-02']
    assert row['season'] == f'{y}/{str(y+1)[-2:]}'
    assert year == int(row['july_june_nights']) and winter == int(row['winter_nights'])
    assert math.isclose(winter * 100 / year, float(row['winter_pct']), abs_tol=1e-10)
assert not expected

annual = read(DATA / 'processed/annual_nights_cv.csv')
expected = {(g, y) for g in regions for y in range(2020, 2026)}
for row in annual:
    g, y = row['geo'], int(row['year'])
    expected.remove((g, y))
    values = [counts[g, f'{y}-{m:02d}'] for m in range(1, 13)]
    assert math.isclose(pstdev(values) / fmean(values), float(row['nights_cv']), abs_tol=1e-10)
assert not expected
print(f'Verified {len(winters)} winter totals and shares and {len(annual)} annual CVs.')
