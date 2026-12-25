# -*- coding: utf-8 -*-
"""بيانات منظمة (JSON-LD) وربط داخلي بين المواضيع."""
import os, sys, json, glob, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS as TP

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

PARTS = {p['n']: (p['ar'], p['en']) for p in TP}

def topics():
    out = []
    for p in TP:
        for sec in p['sections']:
            for t in sec['topics']:
                slug = t[0]
                f = os.path.join(ROOT, 'data', slug + '.json')
                if not os.path.exists(f):
                    continue
                d = json.load(open(f, encoding='utf-8'))
                out.append({'slug': slug, 'part': p['n'], 'ar': d['ar']['title'], 'en': d['en']['title'],
                            'sub_ar': d['ar']['sub'], 'sub_en': d['en']['sub']})
    return out

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def breadcrumb(t):
    items = [
        {"@type": "ListItem", "position": 1, "name": "Itqan CPA", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": PARTS[t['part']][1], "item": SITE + "/part%d.html" % t['part']},
        {"@type": "ListItem", "position": 3, "name": t['en'], "item": SITE + "/" + t['slug'] + ".html"},
    ]
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})

def learning(t):
    return ld({
        "@context": "https://schema.org", "@type": "LearningResource",
        "name": t['en'], "description": t['sub_en'],
        "url": SITE + "/" + t['slug'] + ".html",
        "inLanguage": ["ar", "en"], "learningResourceType": "Topic explanation",
        "isPartOf": {"@type": "Course", "name": "Itqan CPA", "url": SITE + "/"},
        "educationalLevel": "Professional certification",
        "about": {"@type": "Thing", "name": "Uniform CPA Examination (CPA)"},
        "provider": {"@type": "Organization", "name": "Itqan Network", "url": "https://sites.itqan-ifrs.com"}
    })

def related(t, all_topics):
    same = [x for x in all_topics if x['part'] == t['part']]
    i = [k for k, x in enumerate(same) if x['slug'] == t['slug']][0]
    prev = same[i - 1] if i > 0 else None
    nxt = same[i + 1] if i + 1 < len(same) else None
    out = ['<section class="sec"><h2><span class="ar">تابع من هنا</span><span class="en">Continue from here</span></h2><div class="chips">']
    if prev:
        out.append('<a class="chip" href="%s.html"><span class="ar">السابق: %s</span><span class="en">Previous: %s</span></a>'
                   % (prev['slug'], esc(prev['ar'][:44]), esc(prev['en'][:44])))
    if nxt:
        out.append('<a class="chip" href="%s.html"><span class="ar">التالي: %s</span><span class="en">Next: %s</span></a>'
                   % (nxt['slug'], esc(nxt['ar'][:44]), esc(nxt['en'][:44])))
    out.append('<a class="chip" href="part%d.html"><span class="ar">%s</span><span class="en">%s</span></a>'
               % (t['part'], PARTS[t['part']][0], PARTS[t['part']][1]))
    out.append('<a class="chip" href="mock.html"><span class="ar">امتحان محاكي بالوقت</span><span class="en">Timed mock exam</span></a>')
    out.append('<a class="chip" href="cards.html"><span class="ar">بطاقات واختبار سريع</span><span class="en">Flashcards and quick quiz</span></a>')
    out.append('<a class="chip" href="glossary.html"><span class="ar">قاموس المصطلحات</span><span class="en">Glossary</span></a>')
    out.append('<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">PDF الموضوع</span><span class="en">Topic PDF</span></a>' % t['slug'])
    out.append('</div></section>')
    return ''.join(out)

def patch_topics():
    ts = topics()
    n = 0
    for t in ts:
        f = os.path.join(ROOT, t['slug'] + '.html')
        s = open(f, encoding='utf-8').read()
        if 'BreadcrumbList' in s:
            continue
        block = breadcrumb(t) + learning(t) + related(t, ts)
        if '<div class="note" id="rdbar"' in s:
            s = s.replace('<div class="note" id="rdbar"', block + '<div class="note" id="rdbar"', 1)
        elif '<div class="printfoot">' in s:
            s = s.replace('<div class="printfoot">', block + '<div class="printfoot">', 1)
        else:
            continue
        open(f, 'w', encoding='utf-8').write(s)
        n += 1
    print('topics patched', n)

def patch_index():
    f = os.path.join(ROOT, 'index.html')
    s = open(f, encoding='utf-8').read()
    if 'FAQPage' in s or '"@type": "Course"' in s or 'ItqanCIAOrg' in s:
        print('index already has JSON-LD')
        return
    org = ld({
        "@context": "https://schema.org", "@type": "Organization",
        "name": "Itqan CPA", "alternateName": "إتقان CPA",
        "url": SITE + "/", "logo": SITE + "/assets/logo.svg",
        "sameAs": ["https://sites.itqan-ifrs.com"],
        "founder": {"@type": "Person", "name": "Elsayed Ibrahim"},
        "description": "Free Arabic and English study site for the Uniform CPA Examination."
    })
    site = ld({
        "@context": "https://schema.org", "@type": "WebSite",
        "name": "Itqan CPA", "url": SITE + "/", "inLanguage": ["ar", "en"]
    })
    course = ld({
        "@context": "https://schema.org", "@type": "Course",
        "name": "CPA exam preparation — Arabic and English",
        "description": "Full coverage of the six CPA sections: 34 topics, explained questions, a question bank, a timed mock exam, flashcards, a glossary and PDFs.",
        "url": SITE + "/", "inLanguage": ["ar", "en"],
        "provider": {"@type": "Organization", "name": "Itqan Network", "url": "https://sites.itqan-ifrs.com"},
        "isAccessibleForFree": True,
        "about": {"@type": "Thing", "name": "Uniform CPA Examination (CPA)"},
        "hasCourseInstance": [{
            "@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT40H"
        }]
    })
    block = org + site + course
    if '</main>' in s:
        s = s.replace('</main>', block + '</main>', 1)
    else:
        s = s.replace('</body>', block + '</body>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print('index patched')

def patch_faq_quiz():
    """Quiz schema على صفحة المحاكي وصفحة البطاقات."""
    for name, title, desc in [('mock.html', 'CPA timed mock exam', 'A timed mock exam across the six CPA sections with explained answers.'),
                              ('cards.html', 'CPA flashcards and quick quiz', 'Term flashcards and a ten-question quick quiz for the CPA exam.')]:
        f = os.path.join(ROOT, name)
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        if 'LearningResource' in s:
            continue
        block = ld({
            "@context": "https://schema.org", "@type": "LearningResource",
            "name": title, "description": desc, "url": SITE + "/" + name,
            "inLanguage": ["ar", "en"], "learningResourceType": "Quiz",
            "isAccessibleForFree": True,
            "isPartOf": {"@type": "Course", "name": "Itqan CPA", "url": SITE + "/"}
        })
        if '</main>' in s:
            s = s.replace('</main>', block + '</main>', 1)
        else:
            s = s.replace('</body>', block + '</body>', 1)
        open(f, 'w', encoding='utf-8').write(s)
        print('patched', name)

if __name__ == '__main__':
    patch_topics()
    patch_index()
    patch_faq_quiz()
