# -*- coding: utf-8 -*-
"""دمج أقسام إضافية في ملف موضوع: data/exp/<slug>.json يُضاف قبل قسم الملخص، ثم تُعاد بناء الشرائح."""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))

def load(p):
    return json.load(open(p, encoding='utf-8'))

def merge(slug):
    tp = os.path.join(ROOT, 'data', slug + '.json')
    ep = os.path.join(ROOT, 'data', 'exp', slug + '.json')
    if not os.path.exists(ep):
        print('no expansion for', slug); return
    d = load(tp); e = load(ep)
    new = e['sections']
    secs = d['sections']
    # موضع الإدراج: قبل آخر قسم (الملخص)
    idx = len(secs) - 1
    d['sections'] = secs[:idx] + new + secs[idx:]
    chips = [[s['h_ar'], s['h_en']] for s in d['sections']] + [['أسئلة', 'Questions']]
    d['chips'] = chips
    open(tp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    print('merged', slug, 'sections now', len(d['sections']), 'chips', len(chips))

if __name__ == '__main__':
    for s in (sys.argv[1:] or []):
        merge(s)
