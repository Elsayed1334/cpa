# -*- coding: utf-8 -*-
"""حزمة PDF واحدة لكل قسم: غلاف + ملفات المواضيع مدموجة."""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS as TP

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'
LABEL = {p['n']: (p['ar'], p['en']) for p in TP}


def ad(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))


def topics_of(part):
    out = []
    for p in TP:
        if p['n'] != part:
            continue
        for s in p['sections']:
            for t in s['topics']:
                out.append({'slug': t[0], 'ar': t[1], 'en': t[2]})
    return out


def cover(part, ts):
    ar_t, en_t = LABEL[part]
    body = ['<h1><span class="ar">حزمة %s — إتقان CPA</span><span class="en">%s bundle — Itqan CPA</span></h1>' % (ar_t, en_t)]
    body.append('<p class="sub"><span class="ar">كل موضوعات %s في ملف واحد: %s موضوعًا، كل موضوع بشجرته وأقسامه السبعة وحالته العملية وأسئلته وملخصه وقواعده.</span>'
                '<span class="en">Every topic in %s in one file: %d topics, each with its tree, seven sections, practice case, questions, summary and rules.</span></p>'
                % (ar_t, ad(len(ts)), en_t, len(ts)))
    body.append('<section class="sec"><h2><span class="ar">المحتويات</span><span class="en">Contents</span></h2><ol>')
    for t in ts:
        body.append('<li>%s — <span class="en">%s</span></li>' % (t['ar'], t['en']))
    body.append('</ol></section>')
    body.append('<p class="fine"><span class="ar">إتقان CPA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على مخططات امتحان CPA الرسمية الصادرة عن AICPA.</span>'
                '<span class="en">Itqan CPA — prepared by Itqan Network — Accountant: Elsayed Ibrahim. Original content built on the official AICPA CPA Exam Blueprints.</span></p>')
    doc = B.page('%s — إتقان CPA' % ar_t, 'حزمة PDF لموضوعات %s' % en_t, SITE + '/part%d.html' % part, ''.join(body))
    src = os.path.join(ROOT, '_bundle_cover_%d.html' % part)
    open(src, 'w', encoding='utf-8').write(doc)
    dst = os.path.join(ROOT, 'pdfs', '_cover_part%d.pdf' % part)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + dst, 'file://' + src],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    os.remove(src)
    return dst


def build(part):
    ts = topics_of(part)
    pdfs = [os.path.join(ROOT, 'pdfs', t['slug'] + '.pdf') for t in ts]
    missing = [p for p in pdfs if not os.path.exists(p)]
    if missing:
        print('missing pdfs', missing)
        return
    cv = cover(part, ts)
    out = os.path.join(ROOT, 'pdfs', 'cpa-part%d.pdf' % part)
    subprocess.run(['pdfunite', cv] + pdfs + [out], check=True)
    os.remove(cv)
    print('bundle part%d' % part, len(ts), 'topics', os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    for p in [x['n'] for x in TP]:
        build(p)
