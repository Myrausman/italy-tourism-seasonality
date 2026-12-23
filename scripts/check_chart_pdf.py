"""Verify lossless chart images and matching figure alt text. Requires PyMuPDF and Pillow."""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('pdf', type=Path)
parser.add_argument('--charts', type=int, nargs='+', choices=range(1,9), default=list(range(1,9)))
parser.add_argument('--review', action='store_true', help='Allow a proof containing flagged charts')
args = parser.parse_args()
specs = json.loads((ROOT/'exercises/11-checks/exports.json').read_text())
doc = pymupdf.open(args.pdf)
images = {}
for page in doc:
    for xref, *_ in page.get_images():
        pix = pymupdf.Pixmap(doc,xref)
        if pix.n == 3:
            images.setdefault((pix.width, pix.height, hashlib.sha256(pix.samples).digest()), []).append(page.number+1)
alts = {doc.xref_get_key(x,'Alt')[1] for x in range(1,doc.xref_length())
        if doc.xref_get_key(x,'S')[1]=='/Figure'}
errors = []
for number in args.charts:
    spec = specs[number-1]
    path = ROOT/spec['path']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=spec['sha256']:
        errors.append(f'{number} export changed since testing')
    with Image.open(path) as im:
        key = (*im.size, hashlib.sha256(im.convert('RGB').tobytes()).digest())
    if key not in images:
        errors.append(f'{number} exact RGB image absent or recompressed')
    if spec['alt'] not in alts:
        errors.append(f'{number} figure alt text missing or different')
    if spec['pending'] and not args.review:
        errors.append(f"{number} {spec['pending']}")
    print(number, path.name, 'pages', images.get(key, []))
if errors:
    raise SystemExit('\n'.join(errors))
print('Selected PNGs match the PDF pixels and all selected descriptions occur as figure tags.')
