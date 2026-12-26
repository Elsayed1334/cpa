#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات إتقان CPA من ملفات JSON."""
import json, os, html, subprocess, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

HEAD = '''<!doctype html>
<html lang="ar" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__URL__">
<meta property="og:title" content="__TITLE__"><meta property="og:description" content="__DESC__"><meta property="og:type" content="article">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/explain.css?v=2">
<style id="brandpalette">
:root{--navy:#0b1a33;--gold:#c9a227;--gold2:#e6c878;--teal:#c9a227;--bg:#f7f5ee;--line:#0b1a3322}
header.top{background:linear-gradient(90deg,#0b1a33,#152b52);border-bottom:3px solid var(--gold);box-shadow:0 1px 10px #0b1a3344}
header.top .brand{color:#f4ecd8}
header.top a.l{color:#e8e0cd}
header.top a.l:hover{color:#fff}
header.top .lang{background:var(--gold);color:#0b1a33}
.nav .brand img{width:auto;height:54px;border-radius:10px;background:#0b1a33;padding:2px;box-shadow:0 0 0 1px var(--gold)}
footer{background:#0b1a33;color:#efe7d3}
footer a{color:var(--gold2)}
</style>
</head><body>
<header class="top"><div class="nav">
<a class="brand" href="index.html"><img src="assets/logo.jpg" alt="CPA" class="blogo"><span class="ar">إتقان CPA</span><span class="en">Itqan CPA</span></a>
<span class="sp"></span>
<a class="l" href="part1.html"><span class="ar">AUD</span><span class="en">AUD</span></a>
<a class="l" href="part2.html"><span class="ar">FAR</span><span class="en">FAR</span></a>
<a class="l" href="part3.html"><span class="ar">REG</span><span class="en">REG</span></a><a class="l" href="disc.html"><span class="ar">التخصص</span><span class="en">Discipline</span></a>
<a class="l" href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>
<a class="l" href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a>
<a class="l" href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>
<a class="l" href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a>
<a class="l" href="glossary.html"><span class="ar">قاموس</span><span class="en">Glossary</span></a>
<a class="l" href="cards.html"><span class="ar">بطاقات</span><span class="en">Cards</span></a>
<a class="l" href="faq.html"><span class="ar">أسئلة</span><span class="en">FAQ</span></a>
<button class="lang" id="lg" type="button">English</button>
</div></header>
<main>
'''

FOOT = '''</main>
<footer><div class="in">
<p><b><span class="ar">إتقان CPA</span><span class="en">Itqan CPA</span></b> — <span class="ar">موقع مجاني لدراسة شهادة المحاسب العام المعتمد CPA: شرح، حالات عملية، أسئلة مشروحة، وامتحانات.</span><span class="en">A free CPA study site: explanations, practice cases, explained questions and mock exams.</span></p>
<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap"><a href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a><a href="part1.html">AUD</a><a href="part2.html">FAR</a><a href="part3.html">REG</a><a href="disc.html"><span class="ar">التخصص</span><span class="en">Discipline</span></a><a href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a><a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a><a href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a><a href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a><a href="glossary.html"><span class="ar">قاموس</span><span class="en">Glossary</span></a><a href="cards.html"><span class="ar">بطاقات</span><span class="en">Cards</span></a><a href="faq.html"><span class="ar">أسئلة</span><span class="en">FAQ</span></a></p>
<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap"><a href="https://sites.itqan-ifrs.com">كل المواقع</a><a href="https://itqan-ifrs.com">IFRS</a><a href="https://zomala.itqan-ifrs.com">SOCPA</a><a href="https://cia.itqan-ifrs.com">CIA</a><a href="https://cma.itqan-ifrs.com">CMA</a><a href="https://cpa.itqan-ifrs.com">CPA</a><a href="https://cfa.itqan-ifrs.com">CFA</a><a href="https://esaa.itqan-ifrs.com">ESAA</a><a href="https://quiz.itqan-ifrs.com">Quiz</a><a href="https://itqan-ifrs.com">IFRS</a></p>
<p class="fine"><span class="ar">من إعداد <a href="index.html" style="color:inherit;text-decoration:underline">إتقان CPA</a> — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على مخططات امتحان CPA الرسمية الصادرة عن AICPA، وليس منقولًا من مواد محمية الحقوق.</span><span class="en">Prepared by <a href="index.html" style="color:inherit;text-decoration:underline">Itqan CPA</a> — Accountant: Elsayed Ibrahim. Original content built on the official AICPA CPA Exam Blueprints; no copyrighted materials reproduced.</span></p>
</div></footer>
<script>
(function(){
  var K='cia-lang';
  function setLang(l){
    document.documentElement.lang=l;
    document.documentElement.dir = l==='ar' ? 'rtl' : 'ltr';
    var b=document.getElementById('lg');
    if(b) b.textContent = l==='ar' ? 'English' : 'العربية';
    try{localStorage.setItem(K,l)}catch(e){}
  }
  var saved='ar'; try{saved=localStorage.getItem(K)||'ar'}catch(e){}
  setLang(saved);
  document.addEventListener('click',function(e){
    if(e.target && e.target.id==='lg'){ setLang(document.documentElement.lang==='ar'?'en':'ar'); }
  });
})();
</script>
</body></html>
'''

def page(title, desc, url, body):
    return (HEAD.replace('__TITLE__', esc(title)).replace('__DESC__', esc(desc)).replace('__URL__', url)
            + body + FOOT)

def block(b, lang):
    t = b.get('type')
    if t == 'p':
        return '<p>%s</p>' % esc(b['t'])
    if t == 'h':
        return '<h3>%s</h3>' % esc(b['t'])
    if t == 'ul':
        return '<ul>%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'ol':
        return '<ol>%s</ol>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'note':
        return '<div class="note">%s</div>' % esc(b['t'])
    if t == 'table':
        head = ''.join('<th>%s</th>' % esc(h) for h in b['head'])
        rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in b['rows'])
        cap = '<div class="muted" style="font-size:13.5px;margin:10px 0 2px;font-weight:700">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '%s<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cap, head, rows)
    if t == 'calc':
        lines = ''.join('<div class="cl"><span>%s</span><b>%s</b></div>' % (esc(a), esc(c)) for a, c in b['lines'])
        cap = '<div style="font-weight:800;margin:0 0 6px">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '<div class="calc">%s%s</div>' % (cap, lines)
    if t == 'tree':
        def node(n):
            if isinstance(n, str):
                return '<li>%s</li>' % esc(n)
            kids = ''.join(node(k) for k in n.get('kids', []))
            return '<li><span class="tn">%s</span>%s</li>' % (esc(n['t']), ('<ul>%s</ul>' % kids) if kids else '')
        return '<ul class="tree">%s</ul>' % ''.join(node(n) for n in b['items'])
    return ''

def read_mark(slug):
    return ('<div class="note" id="rdbar" data-slug="%s" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">'
            '<span id="rdtxt"><span class="ar">حالة الموضوع: غير مقروء</span><span class="en">Topic status: not marked read</span></span>'
            '<button class="chip" id="rdbtn" type="button"><span class="ar">علّم كمقروء</span><span class="en">Mark as read</span></button>'
            '<a class="chip" href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a></div>'
            '<script>(function(){var K="cpa-read",S=document.getElementById("rdbar").getAttribute("data-slug");'
            'function m(){try{return JSON.parse(localStorage.getItem(K)||"{}")}catch(e){return {}}}'
            'function st(){var o=m(),b=document.getElementById("rdbtn"),t=document.getElementById("rdtxt"),'
            'ar=t.querySelector(".ar"),en=t.querySelector(".en");'
            'if(o[S]){ar.textContent="حالة الموضوع: مقروء \u2713";en.textContent="Topic status: marked read \u2713";'
            'b.querySelector(".ar").textContent="إلغاء التعليم";b.querySelector(".en").textContent="Unmark";}'
            'else{ar.textContent="حالة الموضوع: غير مقروء";en.textContent="Topic status: not marked read";'
            'b.querySelector(".ar").textContent="علّم كمقروء";b.querySelector(".en").textContent="Mark as read";}}'
            'document.getElementById("rdbtn").onclick=function(){var o=m();if(o[S]){delete o[S]}else{o[S]=Date.now()}'
            'try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}st();};st();})();</script>' % slug)

def render_topic(d):
    out = []
    slug = d['slug']
    ar, en = d['ar'], d['en']
    out.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(d['crumb_ar']), esc(d['crumb_en'])))
    out.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(ar['title']), esc(en['title'])))
    out.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (esc(ar['sub']), esc(en['sub'])))
    nsec = len(d['sections'])
    out.append('<div class="chips">' + ''.join(
        '<a class="chip" href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % ('#s%d' % i if i <= nsec else '#q', esc(a), esc(e))
        for i, (a, e) in enumerate(d['chips'], 1)) +
        '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>' % slug)
    out.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' %
               (block({'type': 'tree', 'items': ar['tree']}, 'ar'), block({'type': 'tree', 'items': en['tree']}, 'en')))
    for i, sec in enumerate(d['sections'], 1):
        body_ar = ''.join(block(b, 'ar') for b in sec['ar'])
        body_en = ''.join(block(b, 'en') for b in sec['en'])
        out.append('<section class="sec" id="s%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                   '<div class="ar">%s</div><div class="en">%s</div></section>' %
                   (i, esc(sec['h_ar']), esc(sec['h_en']), body_ar, body_en))
    q_ar = []
    for j, q in enumerate(ar['mcq'], 1):
        opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], esc(o)) for k, o in enumerate(q['opts']))
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div></div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why'])))
    q_en = []
    for j, q in enumerate(en['mcq'], 1):
        opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], esc(o)) for k, o in enumerate(q['opts']))
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div></div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why'])))
    out.append('<section class="sec" id="q"><h2><span class="ar">أسئلة الفصل</span><span class="en">Chapter questions</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' % (''.join(q_ar), ''.join(q_en)))
    out.append(read_mark(slug))
    out.append('<div class="printfoot"><span class="ar">إتقان CPA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
               '<span class="en">Itqan CPA — prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    return page('%s — إتقان CPA' % ar['title'], ar['sub'], '%s/%s.html' % (SITE, slug), ''.join(out))

def build_topic(path):
    d = json.load(open(path, encoding='utf-8'))
    htmlout = render_topic(d)
    out = os.path.join(ROOT, d['slug'] + '.html')
    open(out, 'w', encoding='utf-8').write(htmlout)
    pdf = os.path.join(ROOT, 'pdfs', d['slug'] + '.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + pdf, 'file://' + out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('built', out, os.path.getsize(out), 'pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)

if __name__ == '__main__':
    import sys
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'data', '*.json')))
    for f in files:
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            print('skip', f, e)
            continue
        if not isinstance(d, dict) or 'slug' not in d or 'sections' not in d:
            print('skip (not a topic file)', f)
            continue
        build_topic(f)
