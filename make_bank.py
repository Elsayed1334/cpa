# -*- coding: utf-8 -*-
"""يبني بنوك أسئلة CPA من ملفات المواضيع (data/*.json) ومن ملفات الأسئلة الإضافية (data/qbank/*.json)."""
import json, os, glob
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'assets')

SLUG_PART = {}
for p in PARTS:
    for s in p['sections']:
        for t in s['topics']:
            SLUG_PART[t[0]] = p['n']


def part_of(slug):
    return SLUG_PART.get(slug, 1)


def from_topics():
    items = []
    for f in sorted(glob.glob(os.path.join(DATA, '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        slug = d.get('slug')
        if not slug or slug not in SLUG_PART:
            continue
        ar, en = d['ar'], d['en']
        dom_ar, dom_en = ar['title'], en['title']
        for i, q in enumerate(ar.get('mcq', [])):
            qe = (en.get('mcq') or [])[i] if i < len(en.get('mcq', [])) else None
            items.append({
                'p': part_of(slug), 's': slug, 'd': {'ar': dom_ar, 'en': dom_en},
                'q': {'ar': q['q'], 'en': qe['q'] if qe else ''},
                'o': [{'ar': a, 'en': (qe['opts'][j] if qe and j < len(qe['opts']) else '')}
                      for j, a in enumerate(q['opts'])],
                'a': q['a'],
                'w': {'ar': q['why'], 'en': qe['why'] if qe else ''},
                'x': [{'ar': '', 'en': ''} for _ in q['opts']],
                'lv': 2, 'df': 'medium', 'src': 'topic',
            })
    return items


def from_qbank():
    items = []
    for f in sorted(glob.glob(os.path.join(DATA, 'qbank', '*.json'))):
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            print('skip', f, e)
            continue
        for q in d.get('questions', []):
            if not q.get('p'):
                q['p'] = part_of(q.get('s', ''))
            items.append(q)
    return items


def write_banks(items):
    os.makedirs(OUT, exist_ok=True)
    counts = {}
    for p in [x['n'] for x in PARTS]:
        sub = [q for q in items if q['p'] == p]
        counts[p] = len(sub)
        path = os.path.join(OUT, 'bank-p%d.js' % p)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('window.BANK_P%d = ' % p)
            json.dump(sub, fh, ensure_ascii=False, separators=(',', ':'))
            fh.write(';\n')
        print('bank-p%d.js' % p, len(sub), 'questions', os.path.getsize(path), 'bytes')
    meta = {'counts': counts, 'total': len(items)}
    with open(os.path.join(OUT, 'bank-meta.js'), 'w', encoding='utf-8') as fh:
        fh.write('window.BANK_META = ' + json.dumps(meta, ensure_ascii=False) + ';\n')
    print('meta', meta)


if __name__ == '__main__':
    items = from_topics() + from_qbank()
    write_banks(items)
