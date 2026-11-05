"""Read a supplied DOCX or UTF-8 outline in document order, with a source hash."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
from article_txt import sha
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('input'); a=ap.parse_args()
p=Path(a.input)
print(json.dumps({'source_name':p.name,'sha256':sha(p)},ensure_ascii=False))
if p.suffix.lower() != '.docx':
    print(p.read_text(encoding='utf-8-sig'))
else:
    with ZipFile(p) as z:
        raw=z.read('word/document.xml')
    if b'<!DOCTYPE' in raw or b'<!ENTITY' in raw:
        raise ValueError('XML declarations not supported')
    r=E.fromstring(raw)
    if any(r.iter(W+'del')) or any(r.iter(W+'ins')):
        raise ValueError('Tracked revisions need a resolved input copy')
    for i,el in enumerate(r.find(W+'body')):
        if el.tag==W+'p':
            print(''.join(el.itertext()))
        elif el.tag==W+'tbl':
            print('\n[TABLE '+str(i)+']')
            for row in el.findall(W+'tr'):
                print(' | '.join('\n'.join(''.join(p.itertext()) for p in cell.findall(W+'p')) for cell in row.findall(W+'tc')))
    with ZipFile(p) as z:
        for name in ('word/footnotes.xml','word/endnotes.xml','word/comments.xml'):
            if name in z.namelist():
                print('\n['+name+']\n'+ ' '.join(E.fromstring(z.read(name)).itertext()))
