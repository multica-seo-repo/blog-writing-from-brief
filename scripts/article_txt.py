"""Strict article-txt-v1 parser and validator; Python 3.10+, standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

FIELDS = ['Format', 'Article-ID', 'Language', 'Meta title', 'Meta description']
LINK = re.compile(r'\[([^\[\]\n]+)\]\(([^\s()]+)\)')

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def inline(text):
    """Return text/link tokens. Only HTTP(S) and mailto links are supported."""
    tokens, pos = [], 0
    for m in LINK.finditer(text):
        if m.start() > pos:
            tokens.append(('text', text[pos:m.start()]))
        url = m[2]
        parsed = urlsplit(url)
        if parsed.scheme not in ('https', 'http', 'mailto') or (parsed.scheme != 'mailto' and not parsed.netloc):
            raise ValueError('Unsupported link target: use absolute HTTP(S) or mailto URLs')
        tokens.append(('link', m[1], url))
        pos = m.end()
    if pos < len(text):
        tokens.append(('text', text[pos:]))
    for token in tokens:
        if token[0] == 'text' and ('](' in token[1] or '**' in token[1] or '`' in token[1]):
            raise ValueError('Malformed link or unsupported inline markup (bold/code)')
    return tokens

def cells(line):
    if not line.startswith('|') or not line.endswith('|'):
        raise ValueError('Table rows must start and end with |')
    return [x.strip().replace('&#124;', '|') for x in line[1:-1].split('|')]

def parse(path):
    text = Path(path).read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    if any(ord(c) < 32 and c not in '\n\t' for c in text):
        raise ValueError('Control characters are not supported')
    if text.count('\n=== BODY ===\n') != 1:
        raise ValueError('Expected exactly one === BODY === delimiter on its own line')
    head, body = text.split('\n=== BODY ===\n')
    lines = head.splitlines()
    if len(lines) != len(FIELDS):
        raise ValueError('Expected exactly the five article-txt-v1 metadata fields')
    meta = {}
    for key, line in zip(FIELDS, lines):
        if not line.startswith(key + ': ') or not line[len(key)+2:].strip():
            raise ValueError('Missing or out-of-order metadata: ' + key)
        meta[key] = line[len(key)+2:].strip()
    if meta['Format'] != 'article-txt-v1':
        raise ValueError('Unsupported format version')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', meta['Article-ID']):
        raise ValueError('Article-ID must be a portable identifier')
    if not re.fullmatch(r'[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*', meta['Language']):
        raise ValueError('Language must be a language tag, e.g. en or zh-Hant-HK')
    blocks, paragraph = [], []
    def flush():
        if paragraph:
            blocks.append({'kind':'p', 'text':' '.join(paragraph)})
            paragraph.clear()
    bodylines = body.splitlines()
    i = 0
    while i < len(bodylines):
        line = bodylines[i].strip()
        if not line:
            flush(); i += 1; continue
        h = re.fullmatch(r'H([123]):\s+(.+)', line)
        li = re.fullmatch(r'(- |\d+\. )(.+)', line)
        if h:
            flush(); blocks.append({'kind':'h', 'level':int(h[1]), 'text':h[2]})
        elif li:
            flush(); blocks.append({'kind':'li', 'marker':li[1], 'text':li[2]})
        elif line.startswith('|'):
            flush(); rows = []
            while i < len(bodylines) and bodylines[i].strip().startswith('|'):
                rows.append(cells(bodylines[i].strip())); i += 1
            if len(rows) < 3 or not all(re.fullmatch(r':?-{3,}:?', x) for x in rows[1]):
                raise ValueError('Table needs a header, separator and at least one data row')
            n = len(rows[0])
            if not 1 <= n <= 8 or any(len(row) != n for row in rows):
                raise ValueError('Unequal table columns or more than eight columns')
            blocks.append({'kind':'table','rows':[rows[0]]+rows[2:]}); continue
        elif re.match(r'(H\d:|#{1,6} |```|<[/!A-Za-z])', line):
            raise ValueError('Unsupported body markup; use H1:/H2:/H3: and plain text')
        else:
            paragraph.append(line)
        i += 1
    flush()
    if not blocks or blocks[0].get('level') != 1 or sum(b.get('level') == 1 for b in blocks) != 1:
        raise ValueError('Body must begin with its only H1')
    previous = 1
    for b in blocks:
        if b['kind'] == 'h':
            if b['level'] > previous+1:
                raise ValueError('Heading level skips a parent')
            previous = b['level']
        for s in ([c for row in b['rows'] for c in row] if b['kind']=='table' else [b['text']]):
            inline(s)
    return {'metadata':meta,'blocks':blocks,'sha256':sha(path)}

def summary(article):
    texts = []
    for b in article['blocks']:
        texts.extend([c for row in b['rows'] for c in row] if b['kind']=='table' else [b['text']])
    visible = ' '.join(''.join(t[1] for t in inline(s)) for s in texts)
    return {'article_id':article['metadata']['Article-ID'], 'sha256':article['sha256'],
            'blocks':len(article['blocks']), 'whitespace_tokens':len(visible.split()),
            'han_characters':len(re.findall(r'[\u3400-\u9fff]',visible)),
            'metadata_pixel_check':'not measured by this validator'}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('article'); args=ap.parse_args()
    try:
        print(json.dumps(summary(parse(args.article)),ensure_ascii=False,indent=2))
    except (ValueError, OSError) as e:
        ap.exit(2,str(e)+'\n')
