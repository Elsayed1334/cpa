# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'
PDF = 'https://assets.ctfassets.net/rb9cdnjh59cm/5d2r66sSSE8wJRZTqAshlE/db6dd2e954ef98deb4034417023e8c54/CPA_Exam_Blueprint_2026.pdf'
KIND = {1:'قسم أساسي (Core)',2:'قسم أساسي (Core)',3:'قسم أساسي (Core)',4:'قسم تخصصي (Discipline)',5:'قسم تخصصي (Discipline)',6:'قسم تخصصي (Discipline)'}
KIND_EN = {1:'Core section',2:'Core section',3:'Core section',4:'Discipline section',5:'Discipline section',6:'Discipline section'}

body = ['<h1><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official syllabus coverage</span></h1>',
 '<p class="sub"><span class="ar">مخططات امتحان CPA الرسمية الصادرة عن AICPA (نسخة ٢٠٢٦، سارية من ١ يناير ٢٠٢٦): ثلاثة أقسام أساسية AUD و FAR و REG، وثلاثة أقسام تخصصية BAR و ISC و TCP تختار منها واحدًا. لكل قسم مجالات محتوى رسمية بأوزانها، وهذا الجدول يعرض كل مجال رسمي باسمه الرسمي ووزنه، ومقابله الموضوعات المنشورة التي تغطيه. كل مجالات المخطط الرسمي الـ٢٢ لها موضوعات مكتوبة على الموقع.</span>'
 '<span class="en">The official Uniform CPA Examination Blueprints published by AICPA (2026 edition, effective 1 January 2026): three Core sections, AUD, FAR and REG, and three Discipline sections, BAR, ISC and TCP, of which you choose one. Each section has official content areas with weights; the table lists every official area by its official name and weight next to the published topics covering it. All 22 official blueprint areas have written topics on the site.</span></p>']
total = 0
gaps = []
for p in topics.PARTS:
    body.append('<section class="sec"><h2><span class="ar">%s — %s</span><span class="en">%s — %s</span></h2><div class="tw"><table class="covtable"><thead><tr>'
                '<th><span class="ar">مجال المخطط الرسمي</span><span class="en">Official blueprint area</span></th>'
                '<th><span class="ar">الوزن الرسمي</span><span class="en">Official weight</span></th>'
                '<th><span class="ar">موضوعاتنا</span><span class="en">Our topics</span></th></tr></thead><tbody>' % (p['ar'], KIND[p['n']], p['en'], KIND_EN[p['n']]))
    for s in p['sections']:
        lis = []
        for slug, ta, te in s['topics']:
            if os.path.exists(os.path.join(ROOT, slug + '.html')):
                lis.append('<li><a href="%s.html">%s<br><span class="en">%s</span></a></li>' % (slug, ta, te)); total += 1
        if not lis: gaps.append('%s.%s' % (p['n'], s['k']))
        cell = '<ul class="cov">%s</ul>' % ''.join(lis) if lis else '<span class="ar">لا يوجد موضوع بعد</span><span class="en">No topic yet</span>'
        body.append('<tr><td><b>%s.</b> %s<br><span class="en">%s. %s</span></td><td>%s%%</td><td>%s</td></tr>' % (s['k'], s['ar'], s['k'], s['en'], s['pct'], cell))
    body.append('</tbody></table></div><p class="fine"><span class="ar">صفحة القسم على الموقع: <a href="part%d.html">%s</a>.</span><span class="en">The section page on this site: <a href="part%d.html">%s</a>.</span></p></section>' % (p['n'], p['ar'], p['n'], p['en']))
body.append('<p class="fine"><span class="ar">إجمالي الموضوعات المنشورة المدرجة: %d. مجالات المخطط الرسمي بدون موضوع: %d من 22%s.</span><span class="en">Total published topics listed: %d. Official blueprint areas without a topic: %d of 22%s.</span></p>' % (total, len(gaps), (' (' + '، '.join(gaps) + ')') if gaps else '', total, len(gaps), (' (' + ', '.join(gaps) + ')') if gaps else ''))
body.append('<section class="sec"><h2><span class="ar">المصدر والنسخة</span><span class="en">Source and version</span></h2><p class="fine">'
 '<span class="ar">AICPA — مخططات امتحان CPA ٢٠٢٦ (Uniform CPA Examination Blueprints)، النسخة السارية من ١ يناير ٢٠٢٦: <a href="%s" target="_blank" rel="noopener">تحميل المخططات الرسمية (PDF)</a>. أسماء مجالات المحتوى وأوزانها منقولة كما هي من المخطط، والشرح والأسئلة من تأليفنا.</span>'
 '<span class="en">AICPA — the 2026 Uniform CPA Examination Blueprints, version effective 1 January 2026: <a href="%s" target="_blank" rel="noopener">official blueprints (PDF)</a>. Content-area names and weights are verbatim; the explanations and questions are ours.</span></p></section>' % (PDF, PDF))
open(os.path.join(ROOT,'coverage.html'),'w',encoding='utf-8').write(B.page('تغطية المنهج الرسمي — CPA','Official coverage of the AICPA 2026 Uniform CPA Examination Blueprints: every official content area and weight, and the published topic covering it.', SITE+'/coverage.html', ''.join(body)))
print('coverage.html topics', total)
