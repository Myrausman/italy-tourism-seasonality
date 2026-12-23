"""Measure the four Exercise 11 PNGs. Requires Pillow, numpy, colorspacious 1.1.2."""
import csv
from itertools import combinations
from pathlib import Path

import numpy as np
from colorspacious import cspace_convert
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
VIS = ROOT / 'visualisations'
OUT = ROOT / 'exercises' / '11-checks'
OUT.mkdir(exist_ok=True)


def png(path, size):
    with Image.open(VIS / path) as im:
        assert im.size == size, f'Recheck sampling coordinates for {path}'
        return np.asarray(im.convert('RGB'))


def hexcode(rgb):
    return '#%02X%02X%02X' % tuple(rgb)


def rgb(code):
    return np.array(list(bytes.fromhex(code[1:]))) / 255


def luminance(c):
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]


def ratio(a, b):
    lo, hi = sorted((luminance(rgb(a)), luminance(rgb(b))))
    return (hi + .05) / (lo + .05)


checks = []


def check(chart, item, a, b='#FFFFFF', threshold=3):
    score = ratio(a, b)
    checks.append([chart, item, a, b, f'{score:.4f}', threshold, 'Pass' if score >= threshold else 'Below'])


def darkest(area):
    return hexcode(area.reshape(-1, 3)[area.sum(axis=2).argmin()])


sc = png('tableau/summer_concentration_arrivals_vs_nights.png', (821, 711))
for name, area in [('Title', sc[:38, :660]), ('Y title', sc[43:640, :28]),
                   ('X title', sc[685:, 80:640]), ('Y ticks', sc[40:658, 31:55]),
                   ('X ticks', sc[660:680, 61:670]), ('Shape key labels', sc[62:185, 702:754]),
                   ('Colour key labels', sc[213:330, 702:754])]:
    check('Tableau', name, darkest(area), threshold=4.5)
check('Tableau', 'Shape key symbols', darkest(sc[62:185, 680:701]))
markers = [hexcode(sc[y, 690]) for y in range(221, 322, 20)]
for year, colour in enumerate(markers, 2020):
    assert np.any(np.all(sc[44:654, 60:670] == np.rint(rgb(colour)*255), axis=2))
    for bg in ['#FFFFFF', '#F2F2F2']:
        check('Tableau', str(year), colour, bg)
for a, b in combinations(markers, 2):
    check('Tableau', 'Potential overlap', a, b)

teal, rust = '#176075', '#AE4822'
for title, file, size in [
    ('National', 'italy_monthly_tourism_2020_2025', (2000, 1000)),
    ('Residence', 'overnight_stays_by_residence_2022_2025', (1800, 800)),
    ('Heatmaps', 'regional_summer_concentration_2020_2025', (2000, 1400))
]:
    im = png('matplotlib/' + file + '.png', size)
    for col in ['#000000', '#4D4D4D'] + ([] if title == 'Heatmaps' else [teal, rust]):
        assert np.any(np.all(im == np.rint(rgb(col)*255), axis=2))
        check(title, 'Labels' if col == '#000000' else 'Note' if col == '#4D4D4D' else 'Series',
              col, threshold=4.5 if col in ['#000000', '#4D4D4D'] else 3)
check('National', 'Guide', '#EBEBEB')
check('Residence', 'Baseline', '#808080')
check('Residence', 'Crossing', teal, rust)
for col in [teal, rust]:
    check('National', 'Series on guide', col, '#EBEBEB')
    check('Residence', 'Series on baseline', col, '#808080')

# Read the centres of the two 21 x 6 panels in the exported PNG.
with (ROOT / 'data/processed/regional_summer.csv').open() as f:
    data = list(csv.DictReader(f))
regions = list(dict.fromkeys(r['region'] for r in data))
assert len(regions) == 21 and len({(r['region'],r['year']) for r in data}) == len(data) == 126
assert sum(float(r['nights_summer_pct']) > float(r['arrivals_summer_pct']) for r in data) == 123
pairs = []
for title, start in [('Arrivals', 304), ('Nights', 1053)]:
    cells = {}
    for i, region in enumerate(regions):
        for j in range(6):
            colour = hexcode(im[int(107+(i+.5)*1195/21), int(start+(j+.5)*718/6)])
            label = f'{region} {2020+j}'
            cells[i,j] = label, colour
            for key in [(i-1,j), (i,j-1)]:
                if key in cells:
                    other, c = cells[key]
                    check(title, f'{other} / {label}', c, colour)
                    pairs.append((c, colour))
assert len(pairs) == 450
with (OUT / 'contrast.csv').open('w', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['chart','element','colour','adjacent','ratio','reference','result'])
    writer.writerows(checks)

# Simulate sampled colours, preserving the original PNGs.
colours = sorted(set(markers + [teal,rust] + [c for pair in pairs for c in pair]))
values = np.array([rgb(c) for c in colours])
with (OUT / 'simulation.csv').open('w', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['mode','original','simulated'])
    for mode in ['original','protanomaly','deuteranomaly','tritanomaly','greyscale']:
        if mode == 'original':
            sim = values
        elif mode == 'greyscale':
            y = luminance(values)
            sim = np.repeat(np.where(y <= .0031308, 12.92*y, 1.055*y**(1/2.4)-.055)[:,None], 3, axis=1)
        else:
            sim = cspace_convert(values, {'name':'sRGB1+CVD','cvd_type':mode,'severity':100}, 'sRGB1')
        lookup = dict(zip(colours, map(hexcode, np.rint(np.clip(sim,0,1)*255).astype(int))))
        writer.writerows([mode, c, v] for c,v in lookup.items())
        low = sum(ratio(lookup[a],lookup[b]) < 3 for a,b in pairs)
        passed = [2020+i for i,c in enumerate(markers) if ratio(lookup[c],'#FFFFFF') >= 3]
        print(mode, 'heatmap below', low, 'marker years passing', passed,
              'line ratios', [round(float(ratio(lookup[c],"#FFFFFF")),2) for c in [teal,rust]],
              'crossing', round(ratio(lookup[teal],lookup[rust]),2))

# A keyboard-readable alternative to hovering or decoding two close fills.
with (OUT / 'regional-shares.md').open('w') as f:
    print('# Regional summer shares, 2020–2025\n', file=f)
    print('June–August as a percentage of the same calendar year. Each row represents one region. '
          'The gap is the share of nights minus the share of arrivals in percentage points, '
          'calculated before rounding. [Full precision CSV](../../data/processed/regional_summer.csv)\n', file=f)
    for year in range(2020, 2026):
        print(f'## {year}\n', file=f)
        print('| Region | Arrivals | Overnight stays | Gap in points |\n| --- | ---: | ---: | ---: |', file=f)
        for r in sorted(data, key=lambda row: row['region']):
            if int(r['year']) == year:
                a, b = float(r['arrivals_summer_pct']), float(r['nights_summer_pct'])
                print(f"| {r['region']} | {a:.2f}% | {b:.2f}% | {b-a:+.2f} |", file=f)
        if year < 2025:
            print(file=f)
