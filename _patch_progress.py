import re, io

# ---------- 1. build.py: add read_mark and call it ----------
bp = '/downloads/cpa/build.py'
s = open(bp, encoding='utf-8').read()

if 'def read_mark(' not in s:
    read_mark = '''def read_mark(slug):
    return ('<div class="note" id="rdbar" data-slug="%s" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">'
            '<span id="rdtxt"><span class="ar">حالة الموضوع: غير مقروء</span><span class="en">Topic status: not marked read</span></span>'
            '<button class="chip" id="rdbtn" type="button"><span class="ar">علّم كمقروء</span><span class="en">Mark as read</span></button>'
            '<a class="chip" href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a></div>'
            '<script>(function(){var K="cpa-read",S=document.getElementById("rdbar").getAttribute("data-slug");'
            'function m(){try{return JSON.parse(localStorage.getItem(K)||"{}")}catch(e){return {}}}'
            'function st(){var o=m(),b=document.getElementById("rdbtn"),t=document.getElementById("rdtxt"),'
            'ar=t.querySelector(".ar"),en=t.querySelector(".en");'
            'if(o[S]){ar.textContent="حالة الموضوع: مقروء \\u2713";en.textContent="Topic status: marked read \\u2713";'
            'b.querySelector(".ar").textContent="إلغاء التعليم";b.querySelector(".en").textContent="Unmark";}'
            'else{ar.textContent="حالة الموضوع: غير مقروء";en.textContent="Topic status: not marked read";'
            'b.querySelector(".ar").textContent="علّم كمقروء";b.querySelector(".en").textContent="Mark as read";}}'
            'document.getElementById("rdbtn").onclick=function(){var o=m();if(o[S]){delete o[S]}else{o[S]=Date.now()}'
            'try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}st();};st();})();</script>' % slug)

'''
    s = s.replace('def render_topic(d):', read_mark + 'def render_topic(d):', 1)

if 'out.append(read_mark(slug))' not in s:
    s = s.replace("    out.append('<div class=\"printfoot\">", "    out.append(read_mark(slug))\n    out.append('<div class=\"printfoot\">", 1)

open(bp, 'w', encoding='utf-8').write(s)
print('build.py read_mark:', s.count('read_mark'))

# ---------- 2. make_progress.py ----------
src = open('/downloads/cia/make_progress.py', encoding='utf-8').read()

src = src.replace("SITE = 'https://cia.itqan-ifrs.com'", "SITE = 'https://cpa.itqan-ifrs.com'")
src = src.replace("import build as B", "import build as B\nfrom topics import PARTS as TP")

# PARTS map
old_parts = re.search(r"PARTS = \{1:.*?\}\n", src, re.S).group(0)
new_parts = "PARTS = {p['n']: (p['ar'], p['en']) for p in TP}\nSLUG_PART = {}\nfor _p in TP:\n    for _s in _p['sections']:\n        for _t in _s['topics']:\n            SLUG_PART[_t[0]] = _p['n']\n"
src = src.replace(old_parts, new_parts)

# topics(): enumerate from topics.py
old_topics = re.search(r"def topics\(\):.*?return out\n", src, re.S).group(0)
new_topics = '''def topics():
    out = []
    for p in TP:
        for sec in p['sections']:
            for t in sec['topics']:
                slug = t[0]
                f = os.path.join(ROOT, 'data', slug + '.json')
                if not os.path.exists(f):
                    continue
                d = json.load(open(f, encoding='utf-8'))
                qn = 0
                qf = os.path.join(ROOT, 'data', 'qbank', slug + '.json')
                if os.path.exists(qf):
                    qn = len(json.load(open(qf, encoding='utf-8'))['questions'])
                out.append({'slug': slug, 'part': p['n'], 'ar': d['ar']['title'], 'en': d['en']['title'], 'n': qn})
    return out
'''
src = src.replace(old_topics, new_topics)

# storage keys
src = src.replace("var RES='cia-mock-results', HIST='cia-qhist', READ='cia-read';",
                  "var RES='cpa-mock-results', HIST='cpa-qhist', READ='cpa-read';")
src = src.replace("var TOPICS=window.CIA_TOPICS||[];", "var TOPICS=window.CPA_TOPICS||[];")
src = src.replace("window.CIA_TOPICS=", "window.CPA_TOPICS=")
src = src.replace("function partOf(slug){return +slug.charAt(1);}",
                  "var PMAP=window.CPA_PARTMAP||{};\n  function partOf(slug){return PMAP[slug]||1;}")

# inject part map
src = src.replace("    body.append('<script>window.CPA_TOPICS=",
                  "    body.append('<script>window.CPA_PARTMAP=' + json.dumps(SLUG_PART, ensure_ascii=False) + ';</script>')\n    body.append('<script>window.CPA_TOPICS=")

# titles
src = src.replace("'تقدمي — إتقان CIA'", "'تقدمي — إتقان CPA'")
src = src.replace("'متابعة تقدمك في دراسة CIA: المواضيع المقروءة، نتائج المحاكي، وأضعف المجالات — محفوظة في متصفحك.'",
                  "'متابعة تقدمك في دراسة CPA: المواضيع المقروءة، نتائج المحاكي، وأضعف المجالات — محفوظة في متصفحك.'")

# patch_pages regex + nav anchors
src = src.replace("re.match(r'^c\\d-\\d\\d\\.html$', base)", "re.match(r'^[afrbit]-\\d\\d\\.html$', base)")
src = src.replace("""            s = s.replace('<a class="l" href="mock.html"><span class="ar">المحاكي</span><span class="en">Mock exam</span></a>',
                          '<a class="l" href="mock.html"><span class="ar">المحاكي</span><span class="en">Mock exam</span></a>' + NAV_LINK_TOP, 1)
            s = s.replace('<a href="mock.html"><span class="ar">محاكي الامتحان</span><span class="en">Mock exam</span></a>',
                          '<a href="mock.html"><span class="ar">محاكي الامتحان</span><span class="en">Mock exam</span></a>' + NAV_LINK_FOOT, 1)""",
"""            s = s.replace('<a class="l" href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>',
                          '<a class="l" href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>' + NAV_LINK_TOP, 1)
            s = s.replace('<a href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>',
                          '<a href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>' + NAV_LINK_FOOT, 1)""")

open('/downloads/cpa/make_progress.py', 'w', encoding='utf-8').write(src)
for probe in ['cpa.itqan', 'CPA_TOPICS', 'CPA_PARTMAP', 'cpa-read', "TP", 'CIA']:
    print(probe, src.count(probe))
