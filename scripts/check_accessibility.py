"""Measure the eight Exercise 11 charts and their earlier versions. Requires Pillow, numpy, colorspacious 1.1.2."""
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
# Verify each label separately for the 25–80% export. Exclude axis lines.
for i in range(12):
    x = round(60 + i * 611 / 11)
    y = round(43 + i * 611 / 11)
    for axis, value, area in [
        ('X', 25 + i * 5, sc[662:680, max(61, x-14):min(671, x+16)]),
        ('Y', 80 - i * 5, sc[max(44, y-17):min(654, y+16), 32:54]),
    ]:
        assert (area == 255).all(axis=2).mean() > 0.5, 'Check axis background'
        check('Tableau', f'{axis} tick {value}', darkest(area), threshold=4.5)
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
# Check the actual central glyph pixels and a clear patch of each cell.
ink = '#0B3040'
white = '#FFFFFF'
black = '#000000'
for group, file, size, palette in [
    ('Five winters','italy_winter_nights_and_shares',(2160,900),[ink,black,teal,rust]),
    ('Winter ranking','regional_winter_share_2024_25',(2160,1548),[ink,teal,rust]),
    ('Calendars','three_tourism_calendars_2024',(2340,864),[ink,teal,rust,'#666666']),
    ('Residence print','overnight_stays_by_residence_2022_2025',(1800,800),[black,'#4D4D4D',teal,rust,'#808080'])]:
    folder = 'checked' if group in ['Calendars','Residence print','Winter ranking'] else 'matplotlib'
    arr = png(f'{folder}/{file}.png',size)
    present = {hexcode(c) for n,c in Image.fromarray(arr).getcolors(100000)}
    for colour in palette:
        assert colour in present, (file,colour)
        check(group,'Text or mark on white',colour,white,3 if colour in ['#666666','#808080'] or (group in ['Five winters','Winter ranking'] and colour in [teal,rust]) else 4.5)
for c in [teal,rust,ink]:
    check('Calendars original','Mean line on bar','#666666',c)
for c in [teal,rust]:
    check('Winter ranking original','Guide behind bar',ink,c)
    check('Five winters','Axis beside bar',ink,c)
for group in ['CV original','CV print','Summer print']:
    cv = group.startswith('CV')
    old = group.endswith('original')
    if cv:
        folder = 'matplotlib' if old else 'checked'
        arr = png(folder+'/regional_overnight_cv.png',(1800,1710))
        with (ROOT/'data/processed/annual_nights_cv.csv').open() as f:
            values = {(r['region'],int(r['year'])):float(r['nights_cv']) for r in csv.DictReader(f)}
        names = sorted(regions,key=lambda n:values[n,2024])
        panels = [('CV',.265*1800,.72*1800,.12*1710,.805*1710)]
        check(group,'Headings, tick labels and source',ink,white,4.5)
    else:
        arr = png('checked/regional_summer_concentration_2020_2025.png',(2000,1400))
        names = regions
        panels = [('Arrivals',304,718,107,1195),('Nights',1053,718,107,1195)]
    for label, left, width, top, height in panels:
        for i,region in enumerate(names):
            for j in range(6):
                x,y = int(left+(j+.5)*width/6),int(top+(i+.5)*height/21)
                bg = hexcode(arr[y,x-int(width/16)])
                if not cv:
                    assert bg == hexcode(arr[y-12,x-int(width/16)])
                area = arr[y-16:y+16,x-44:x+44]
                colours_here = {hexcode(c) for n,c in Image.fromarray(area).getcolors(10000) if n>8}
                glyph = [c for c in ([white,ink] if old else [white,black]) if c in colours_here]
                assert len(glyph)==1, (group,i,j,glyph)
                check(group, f'{label} {region} {2020+j}', glyph[0],bg,4.5)
                if cv and values[region,2020+j]==min(values[n,2020+j] for n in names):
                    check(group,'Minimum outline '+str(2020+j),rust if old else ink,bg)
for file in sorted((VIS/'tableau/history').glob('*.png')):
    before = np.asarray(Image.open(file).convert('RGB'))
    for year in range(6):
        check('Tableau '+file.stem,str(2020+year),hexcode(before[221+20*year,690]))
    check('Tableau '+file.stem,'X ticks',darkest(before[660:680,61:670]),white,4.5)

with (OUT / 'contrast.csv').open('w', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['chart','element','colour','adjacent','ratio','reference','result'])
    writer.writerows(checks)

# Simulate sampled colours, preserving the original PNGs.
colours = sorted({c for row in checks for c in row[2:4]})
probes = []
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
        for name,item,a,b,_,ref,_ in checks:
            test = ratio(lookup[a],lookup[b])
            probes.append([mode,name,item,lookup[a],lookup[b],f'{test:.4f}',ref,'Pass' if test >= ref else 'Below'])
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

with (OUT / 'simulated-pairs.csv').open('w', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['mode','chart','element','foreground','background','ratio','reference','result'])
    writer.writerows(probes)
