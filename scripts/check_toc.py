"""Validate a writer's TOC against finished article headings; does not edit text."""
import argparse
import re
from article_txt import parse
TOC = re.compile(r'目錄|目录|^\s*(?:table\s+of\s+contents?|contents|toc)\s*[:：]?\s*$',re.I)
FAQ = re.compile(r'\bFAQs?\b|Frequently\s+Asked\s+Questions|常見問題|常见问题',re.I)
PREFIX = re.compile(r'^\s*(?:[-–—•●▪*]\s+|(?:\d+(?:\.\d+)*|[一二三四五六七八九十]+)[.、)）]\s*)')
def check(article, required=False):
    blocks=article['blocks']
    positions=[i for i,b in enumerate(blocks) if b['kind']=='h' and TOC.search(b['text'])]
    if not positions:
        if required: raise ValueError('Required TOC is missing.')
        return 'No TOC; not required.'
    if len(positions)!=1: raise ValueError('Expected one TOC.')
    start=positions[0]+1
    end=next((i for i in range(start,len(blocks)) if blocks[i]['kind']=='h'),len(blocks))
    entries=blocks[start:end]
    if not entries or any(b['kind']!='p' or PREFIX.match(b['text']) for b in entries):
        raise ValueError('TOC entries must be separate plain paragraphs without presentation prefixes.')
    expected=[];in_faq=False
    for b in blocks[end:]:
        if b['kind']!='h': continue
        if b['level']==2:
            expected.append(b['text']);in_faq=bool(FAQ.search(b['text']))
        elif b['level']==3 and in_faq:
            expected.append(b['text'])
    actual=[b['text'] for b in entries]
    if len(expected)!=len(set(expected)):
        raise ValueError('Duplicate heading labels make TOC targets ambiguous; resolve before delivery.')
    if actual!=expected:
        raise ValueError('TOC must match all body H2s and every FAQ H3 exactly in article order, including conclusion.')
    return f'TOC verified: {len(actual)} entries.'
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('article');ap.add_argument('--required',action='store_true');args=ap.parse_args()
    try: print(check(parse(args.article),args.required))
    except (ValueError,OSError) as exc: ap.exit(2,str(exc)+'\n')
