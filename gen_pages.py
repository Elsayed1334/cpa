# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS, CORE, DISC

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)
AR_D='٠١٢٣٤٥٦٧٨٩'
def ad(n): return ''.join(AR_D[int(c)] for c in str(n))
def published(slug): return os.path.exists(os.path.join(ROOT, slug + '.html'))
def part_by_n(n):
    for p in PARTS:
        if p['n'] == n: return p
    return PARTS[0]

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>') % (
            href, esc(ar), esc(en), esc(note_ar), esc(note_en))

def gen_index():
    total = sum(len(s['topics']) for p in PARTS for s in p['sections'])
    pub = sum(1 for p in PARTS for s in p['sections'] for t in s['topics'] if published(t[0]))
    body = []
    body.append('<h1><span class="ar">إتقان CPA — شهادة المحاسب العام المعتمد بالعربي</span><span class="en">Itqan CPA — the Uniform CPA Examination, explained in Arabic and English</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لكل قسم في امتحان CPA: الأقسام الأساسية الثلاثة AUD و FAR و REG، والأقسام التخصصية الثلاثة BAR و ISC و TCP. لكل موضوع شجرة فهم، وسبعة أقسام، وحالة عملية بالأرقام، وأسئلة بإجابات مشروحة، وملخص، وملف PDF. مبني على مخططات الامتحان الرسمية الصادرة عن AICPA، وليس منقولًا من مواد محمية الحقوق.</span>'
                '<span class="en">Detailed coverage of every CPA section: the three Core sections AUD, FAR and REG, and the three Disciplines BAR, ISC and TCP. Each topic has an understanding tree, seven sections, a numeric practice case, explained questions, a summary and a PDF. Built on the official AICPA exam blueprints; no copyrighted materials reproduced.</span></p>')
    body.append('<div class="chips"><a class="chip" href="part1.html"><span class="ar">AUD</span><span class="en">AUD</span></a>'
                '<a class="chip" href="part2.html"><span class="ar">FAR</span><span class="en">FAR</span></a>'
                '<a class="chip" href="part3.html"><span class="ar">REG</span><span class="en">REG</span></a>'
                '<a class="chip" href="disc.html"><span class="ar">التخصص</span><span class="en">Discipline</span></a>'
                '<a class="chip" href="coverage.html"><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official coverage</span></a>'
                '<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٢ أسبوعًا</span><span class="en">12-week plan</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الأقسام الأساسية الثلاثة</span><span class="en">The three Core sections</span></h2><div class="grid">')
    for n in CORE:
        p = part_by_n(n)
        body.append(card(p['ar'], p['en'], 'part%d.html' % p['n'], 'قسم أساسي إلزامي', 'Required Core section'))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">القسم التخصصي: تختار واحدًا</span><span class="en">The Discipline: you choose one</span></h2><div class="grid">')
    for n in DISC:
        p = part_by_n(n)
        body.append(card(p['ar'], p['en'], 'part%d.html' % p['n'], 'قسم تخصصي', 'Discipline section'))
    if pub >= total:
        count_line = ('<span class="ar">%s موضوعًا في المخطط، وكلها منشورة الآن.</span>'
                      '<span class="en">%d topics in the outline, all of them published now.</span>' % (ad(total), total))
    else:
        count_line = ('<span class="ar">%s موضوعًا في المخطط · %s منشور حتى الآن، والباقي بيتنزّل على دفعات.</span>'
                      '<span class="en">%d topics in the outline · %d published so far, the rest arriving in batches.</span>' % (ad(total), ad(pub), total, pub))
    body.append('</div><p class="fine">%s</p></section>' % count_line)
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the answer starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المخطط مشروح ومربوط بالمعيار', 'Every blueprint area explained against the standards'),
        ('التطبيق المهني', 'Professional application', 'كيف يُطبَّق فعليًا في المهمة أو الإقرار الضريبي', 'How it is applied in a real engagement or return'),
        ('حالة عملية موسّعة', 'Practice case', 'سيناريو كامل بالأرقام والقيود والقرارات', 'A full scenario with numbers, entries and decisions'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الممتحنون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد بإجابات مشروحة', 'Multiple choice with explained answers'),
        ('ملخص وقواعد وPDF', 'Summary, rules, PDF', 'ملخص الفصل وقواعده وملف تحميل', 'Chapter summary, rules and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>ثلاثة أقسام أساسية إلزامية: AUD و FAR و REG، ثم قسم تخصصي واحد تختاره من BAR أو ISC أو TCP.</li>'
                '<li>كل قسم ٤ ساعات على الحاسب، ويشمل أسئلة اختيار من متعدد ومهام محاكاة (TBS).</li>'
                '<li>عدد الأسئلة يختلف بالقسم: من ٥٠ إلى ٨٢ سؤالًا، ومن ٦ إلى ٨ مهام محاكاة.</li>'
                '<li>النجاح ٧٥ من ٩٩ لكل قسم على حدة، والدرجات لا تُجمع.</li>'
                '<li>تُحتسب نتيجة كل قسم على حدة، وصلاحية الائتمان محددة في لوائح المجلس الأعلى للامتحان.</li></ul></div>'
                '<div class="en"><ul><li>Three required Core sections: AUD, FAR and REG, plus one Discipline chosen from BAR, ISC or TCP.</li>'
                '<li>Each section is four hours on computer and mixes multiple-choice questions with task-based simulations (TBS).</li>'
                '<li>Item counts vary by section: 50 to 82 multiple-choice questions and 6 to 8 simulations.</li>'
                '<li>The passing score is 75 on a 0–99 scale for each section; scores do not combine.</li>'
                '<li>Credit for each passed section is governed by the Board of Examiners’ rules on the credit window.</li></ul></div>'
                '<p class="fine"><span class="ar">المصدر: مخططات امتحان CPA الرسمية الصادرة عن AICPA، النسخة السارية من ١ يناير ٢٠٢٦.</span>'
                '<p class="fine"><span class="ar">روابط المصدر الرسمي: <a href="https://assets.ctfassets.net/rb9cdnjh59cm/5d2r66sSSE8wJRZTqAshlE/db6dd2e954ef98deb4034417023e8c54/CPA_Exam_Blueprint_2026.pdf" target="_blank" rel="noopener">مخططات امتحان CPA ٢٠٢٦ (PDF من AICPA)</a> · <a href="https://www.aicpa-cima.com/news/article/aicpa-unveils-blueprints-for-redesigned-cpa-exam" target="_blank" rel="noopener">هيكل CPA Evolution: ثلاثة أقسام أساسية + قسم تخصصي</a></span><span class="en">Official sources: <a href="https://assets.ctfassets.net/rb9cdnjh59cm/5d2r66sSSE8wJRZTqAshlE/db6dd2e954ef98deb4034417023e8c54/CPA_Exam_Blueprint_2026.pdf" target="_blank" rel="noopener">the 2026 Uniform CPA Examination Blueprints (AICPA PDF)</a> · <a href="https://www.aicpa-cima.com/news/article/aicpa-unveils-blueprints-for-redesigned-cpa-exam" target="_blank" rel="noopener">the CPA Evolution structure: three Core sections plus one Discipline</a></span></p>'
                '<span class="en">Source: the official AICPA CPA Exam Blueprints, version effective January 1, 2026.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">منهجية المحتوى</span><span class="en">How the content is written</span></h2>'
                '<div class="ar"><p>كل موضوع مكتوب من الصفر: الشرح والحالات والأسئلة من تأليفنا، مبنية على بنود المخطط الرسمي وعلى معايير المحاسبة والتدقيق والضريبة المتعارف عليها. لا ننسخ نصوصًا من مواد AICPA أو Becker أو Wiley أو Gleim، ولا نعيد نشر أسئلة امتحانات سابقة.</p></div>'
                '<div class="en"><p>Every topic is written from scratch: explanations, cases and questions are ours, built on the official blueprint areas and standard accounting, auditing and tax knowledge. We do not reproduce text from AICPA, Becker, Wiley or Gleim materials, and we do not republish past exam questions.</p></div></section>')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(
        B.page('إتقان CPA — شرح شهادة المحاسب العام المعتمد بالعربي', 'شرح مفصّل لأقسام CPA الستة: AUD و FAR و REG و BAR و ISC و TCP، حالات عملية، أسئلة مشروحة، قواعد وملخصات وPDF.', SITE + '/', ''.join(body)))
    print('index.html')

def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(p['ar'].split(':')[0]), esc(p['en'].split(':')[0])))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[-1]), esc(p['en'].split(': ',1)[-1])))
    kind_ar = 'قسم أساسي' if p['n'] in CORE else 'قسم تخصصي'
    kind_en = 'Core section' if p['n'] in CORE else 'Discipline section'
    body.append('<p class="sub"><span class="ar">%s. أقسام المخطط بنسبها الرسمية، وكل موضوع بصفحة كاملة فيها شجرة الفهم والأقسام السبعة وأسئلة وPDF.</span><span class="en">%s. The blueprint areas with their official weights, each topic on its own page with the understanding tree, the seven sections, questions and a PDF.</span></p>' % (kind_ar, kind_en))
    for s in p['sections']:
        body.append('<section class="sec"><h2><span class="ar">%s. %s — %s%%</span><span class="en">%s. %s — %s%%</span></h2>' % (s['k'], esc(s['ar']), s['pct'], s['k'], esc(s['en']), s['pct']))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
    body.append('<p><a class="chip" href="pdfs/cpa-part%d.pdf" target="_blank" rel="noopener"><span class="ar">تحميل القسم كاملًا PDF</span><span class="en">Download the whole section as one PDF</span></a></p>' % p['n'])
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان CPA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

def gen_disc():
    body = ['<h1><span class="ar">القسم التخصصي: BAR أو ISC أو TCP</span><span class="en">The Discipline: BAR, ISC or TCP</span></h1>',
            '<p class="sub"><span class="ar">بعد الأقسام الأساسية الثلاثة تختار قسمًا تخصصيًا واحدًا فقط. الاختيار قرار مهني مبني على عملك لا على سهولة القسم: من يعمل في التحليل والتقارير المالية يميل إلى BAR، ومن يعمل في تدقيق نظم المعلومات إلى ISC، ومن يعمل في الضريبة إلى TCP.</span>'
            '<span class="en">After the three Core sections you choose exactly one Discipline. The choice is a career decision, not a difficulty decision: financial analysis and reporting work points to BAR, IT audit to ISC, and tax work to TCP.</span></p>',
            '<section class="sec"><h2><span class="ar">الأقسام التخصصية</span><span class="en">The Disciplines</span></h2><div class="grid">']
    for n in DISC:
        p = part_by_n(n)
        body.append(card(p['ar'], p['en'], 'part%d.html' % p['n'], 'أوزان المخطط الرسمية بالتفصيل', 'Official blueprint weights in detail'))
    body.append('</div></section>')
    for n in DISC:
        p = part_by_n(n)
        body.append('<section class="sec"><h2><span class="ar">%s — موضوعات القسم وملفاتها</span><span class="en">%s — the section topics and their files</span></h2>' % (esc(p['ar']), esc(p['en'])))
        for s in p['sections']:
            rows = []
            for slug, ta, te in s['topics']:
                if published(slug):
                    rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
                else:
                    rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
            body.append('<div class="tw"><table><thead><tr><th><span class="ar">%s. %s — %s%%</span><span class="en">%s. %s — %s%%</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div>' % (s['k'], esc(s['ar']), s['pct'], s['k'], esc(s['en']), s['pct'], ''.join(rows)))
        body.append('<p><a class="chip" href="pdfs/cpa-part%d.pdf" target="_blank" rel="noopener"><span class="ar">تحميل القسم كاملًا PDF</span><span class="en">Download the whole section as one PDF</span></a></p></section>' % p['n'])
    body.append('<section class="sec"><h2><span class="ar">كيف تختار</span><span class="en">How to choose</span></h2><div class="tw"><table><thead><tr><th><span class="ar">القسم</span><span class="en">Section</span></th><th><span class="ar">يناسب من</span><span class="en">Best fit</span></th><th><span class="ar">أبرز المحتوى</span><span class="en">Core content</span></th></tr></thead><tbody>'
            '<tr><td>BAR</td><td><span class="ar">المحلل المالي والمحاسب في التقارير</span><span class="en">Financial analysts and reporting accountants</span></td><td><span class="ar">تحليل الأعمال والتقييم والمحاسبة المتقدمة والحكومات</span><span class="en">Business analysis, valuation, advanced accounting, government</span></td></tr>'
            '<tr><td>ISC</td><td><span class="ar">مدقق نظم المعلومات والرقابة الداخلية</span><span class="en">IT auditors and internal control specialists</span></td><td><span class="ar">حوكمة التقنية والبيانات والأمن و SOC</span><span class="en">IT governance, data, security and SOC engagements</span></td></tr>'
            '<tr><td>TCP</td><td><span class="ar">المحاسب الضريبي والمخطط المالي</span><span class="en">Tax accountants and planners</span></td><td><span class="ar">تخطيط ضريبة الفرد والكيان ومعاملات الملكية</span><span class="en">Individual and entity tax planning and property transactions</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">الاختيار لا يغيّر الأقسام الأساسية الثلاثة، ويُحتسب القسم التخصصي كقسم مستقل بنتيجته.</span>'
            '<span class="en">The choice does not change the three Core sections, and the Discipline counts as a separate section with its own score.</span></p></section>')
    open(os.path.join(ROOT, 'disc.html'), 'w', encoding='utf-8').write(
        B.page('القسم التخصصي في CPA — BAR و ISC و TCP', 'How to choose the CPA Discipline section among BAR, ISC and TCP, with the official blueprint weights.', SITE + '/disc.html', ''.join(body)))
    print('disc.html')

def gen_plan():
    weeks = [
        ('١–٣', 'AUD', 'الأخلاقيات والمسؤوليات، المخاطر، الرقابة الداخلية والأهمية النسبية', 'a-01'),
        ('٤–٥', 'AUD', 'الأدلة والعينات والتحليلات والتقديرات، ثم إكمال المهمة والتقارير', 'a-06'),
        ('٦–٨', 'FAR', 'العرض والإيراد، ثم المخزون والأصول الثابتة والإيجارات وحقوق الملكية', 'f-01'),
        ('٩', 'FAR', 'اندماج الأعمال والقوائم الموحدة والحكومات المحلية', 'f-07'),
        ('١٠', 'REG', 'أخلاقيات الضريبة والعقود والكيانات ومعاملات الملكية', 'r-01'),
        ('١١', 'REG', 'ضريبة الأفراد والكيانات: الدخل والخصومات والائتمانات', 'r-05'),
        ('١٢', 'التخصص', 'القسم التخصصي المختار + مراجعة نهائية وامتحان محاكى', 'b-01'),
    ]
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], esc(w[2]), ('<a href="%s.html">صفحة الموضوع</a>' % w[3]) if published(w[3]) else '—') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٢ أسبوعًا</span><span class="en">A 12-week study plan</span></h1>',
            '<p class="sub"><span class="ar">الخطة تفترض قسمًا واحدًا في كل نافذة اختبار، وثلاثة أقسام أساسية ثم قسم تخصصي. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">The plan assumes one section per testing window, three Core sections then one Discipline. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">القسم</span><span class="en">Section</span></th><th><span class="ar">المحتوى</span><span class="en">Content</span></th><th><span class="ar">الرابط</span><span class="en">Link</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % rows,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>تدرّب على المهام المحاكية (TBS) بالأرقام: جدول حسابات وقيد ونتيجة، لا حفظ صياغة.</li>'
            '<li>في الأسبوع الأخير حل امتحانًا كاملًا بالوقت للقسم الذي تقدم له.</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answers.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>Practise task-based simulations with numbers: a computation schedule, an entry and a result, not memorised wording.</li>'
            '<li>In the last week sit a full timed mock for the section you are sitting.</li></ul></div></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة CPA — ١٢ أسبوعًا', 'A 12-week CPA study plan covering the Core sections and the Discipline, week by week.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

def gen_exams():
    rows = [
        ('AUD', 'التدقيق والتأكيد', 'Auditing and Attestation', 'أساسي', 'Core', '٧٨ / 78', '٧ / 7'),
        ('FAR', 'المحاسبة المالية والتقارير', 'Financial Accounting and Reporting', 'أساسي', 'Core', '٥٠ / 50', '٧ / 7'),
        ('REG', 'الضريبة والتنظيم', 'Taxation and Regulation', 'أساسي', 'Core', '٧٢ / 72', '٨ / 8'),
        ('BAR', 'تحليل الأعمال والتقارير', 'Business Analysis and Reporting', 'تخصصي', 'Discipline', '٥٠ / 50', '٧ / 7'),
        ('ISC', 'نظم المعلومات والرقابة', 'Information Systems and Controls', 'تخصصي', 'Discipline', '٨٢ / 82', '٦ / 6'),
        ('TCP', 'الامتثال والتخطيط الضريبي', 'Tax Compliance and Planning', 'تخصصي', 'Discipline', '٦٨ / 68', '٧ / 7'),
    ]
    trs = ''.join('<tr><td><b>%s</b></td><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="ar">%s</span><span class="en">%s</span></td><td>%s</td><td>%s</td><td><span class="ar">٤ ساعات</span><span class="en">4 hours</span></td></tr>' % r for r in rows)
    body = ['<h1><span class="ar">بنية امتحان CPA والاستعداد له</span><span class="en">The CPA Exam: structure and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">ما يقيسه الامتحان، وكيف توزّع وقتك بين الاختيار من متعدد والمهام المحاكية، وكيف تتعامل مع الأسئلة السيناريوية.</span><span class="en">What the exam measures, how to split time between multiple choice and simulations, and how to handle scenario questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الشكل الرسمي</span><span class="en">The official format</span></h2><div class="tw"><table><thead><tr><th><span class="ar">القسم</span><span class="en">Section</span></th><th><span class="ar">الاسم</span><span class="en">Name</span></th><th><span class="ar">النوع</span><span class="en">Type</span></th><th><span class="ar">اختيار من متعدد</span><span class="en">MCQ</span></th><th><span class="ar">مهام محاكية</span><span class="en">TBS</span></th><th><span class="ar">الوقت</span><span class="en">Time</span></th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="fine"><span class="ar">النجاح ٧٥ من ٩٩ لكل قسم. المصدر: مخططات امتحان CPA الرسمية الصادرة عن AICPA، النسخة السارية من ١ يناير ٢٠٢٦.</span>'
            '<p class="fine"><span class="ar">روابط المصدر الرسمي: <a href="https://assets.ctfassets.net/rb9cdnjh59cm/5d2r66sSSE8wJRZTqAshlE/db6dd2e954ef98deb4034417023e8c54/CPA_Exam_Blueprint_2026.pdf" target="_blank" rel="noopener">مخططات امتحان CPA ٢٠٢٦ (PDF من AICPA)</a> · <a href="https://www.aicpa-cima.com/news/article/aicpa-unveils-blueprints-for-redesigned-cpa-exam" target="_blank" rel="noopener">هيكل CPA Evolution: ثلاثة أقسام أساسية + قسم تخصصي</a></span><span class="en">Official sources: <a href="https://assets.ctfassets.net/rb9cdnjh59cm/5d2r66sSSE8wJRZTqAshlE/db6dd2e954ef98deb4034417023e8c54/CPA_Exam_Blueprint_2026.pdf" target="_blank" rel="noopener">the 2026 Uniform CPA Examination Blueprints (AICPA PDF)</a> · <a href="https://www.aicpa-cima.com/news/article/aicpa-unveils-blueprints-for-redesigned-cpa-exam" target="_blank" rel="noopener">the CPA Evolution structure: three Core sections plus one Discipline</a></span></p>'
            '<span class="en">The passing score is 75 on a 0–99 scale per section. Source: the official AICPA CPA Exam Blueprints effective January 1, 2026.</span></p></section>' % trs,
            '<section class="sec"><h2><span class="ar">أوزان المحتوى</span><span class="en">Content area weights</span></h2><div class="ar"><ul>'
            '<li>AUD: الأخلاقيات ١٥–٢٥٪، المخاطر ٢٥–٣٥٪، الأدلة ٣٠–٤٠٪، التقارير ١٠–٢٠٪.</li>'
            '<li>FAR: التقارير المالية ٣٠–٤٠٪، حسابات الميزانية ٣٠–٤٠٪، المعاملات ٢٥–٣٥٪.</li>'
            '<li>REG: الأخلاقيات وإجراءات الضريبة ١٠–٢٠٪، قانون الأعمال ١٥–٢٥٪، معاملات الملكية ٥–١٥٪، الأفراد ٢٢–٣٢٪، الكيانات ٢٣–٣٣٪.</li>'
            '<li>BAR: تحليل الأعمال ٤٠–٥٠٪، المحاسبة الفنية ٣٥–٤٥٪، الحكومات المحلية ١٠–٢٠٪.</li>'
            '<li>ISC: النظم والبيانات ٣٥–٤٥٪، الأمن والخصوصية ٣٥–٤٥٪، تقارير SOC ١٥–٢٥٪.</li>'
            '<li>TCP: الأفراد والتخطيط المالي ٣٠–٤٠٪، امتثال الكيان ٣٠–٤٠٪، تخطيط الكيان ١٠–٢٠٪، معاملات الملكية ١٠–٢٠٪.</li></ul></div>'
            '<div class="en"><ul><li>AUD: ethics 15–25%, risk 25–35%, evidence 30–40%, reporting 10–20%.</li>'
            '<li>FAR: financial reporting 30–40%, balance sheet accounts 30–40%, transactions 25–35%.</li>'
            '<li>REG: ethics and procedures 10–20%, business law 15–25%, property 5–15%, individuals 22–32%, entities 23–33%.</li>'
            '<li>BAR: business analysis 40–50%, technical accounting 35–45%, state and local government 10–20%.</li>'
            '<li>ISC: systems and data 35–45%, security and privacy 35–45%, SOC engagements 15–25%.</li>'
            '<li>TCP: individual and PFP 30–40%, entity compliance 30–40%, entity planning 10–20%, property 10–20%.</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>٤ ساعات لكل قسم = ٢٤٠ دقيقة. احسب نصيب الاختيار من متعدد أولًا ثم اترك للمهام المحاكية ما تحتاجه.</li>'
            '<li>القاعدة العملية: ٩٠ ثانية للسؤال في المتوسط، وأي سؤال ياخد أكثر من دقيقتين يُعلَّم ويُرجع له.</li>'
            '<li>المهمة المحاكية تُقرأ من المطلوب: ما القيد؟ ما المبلغ؟ ما الخيار؟ ثم تُبنى جدول الحساب.</li>'
            '<li>لا تترك سؤالًا فارغًا: لا خصم على الخطأ، والفراغ خسارة مؤكدة.</li>'
            '<li>في أسئلة «أفضل إجراء» اختر ما يقع داخل مسؤولية المدقق أو المعيار، لا الحل الإداري الأوسع.</li></ul></div>'
            '<div class="en"><ul><li>Four hours per section is 240 minutes. Allocate multiple choice first and leave the simulations what they need.</li>'
            '<li>Rule of thumb: 90 seconds per question on average, and flag anything over two minutes.</li>'
            '<li>Read a simulation from the requirement: which entry, which amount, which option, then build the computation.</li>'
            '<li>Never leave a blank: there is no penalty for a wrong answer, and a blank is a certain loss.</li>'
            '<li>In “best action” questions choose what sits inside the auditor’s responsibility or the standard, not the broadest business fix.</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">الامتحانات الكاملة</span><span class="en">Full mock exams</span></h2>'
            '<p><span class="ar">بنك الأسئلة الكامل والامتحانات المحاكية بتتنزّل على دفعات بعد ما تخلص صفحات المواضيع، لأن كل امتحان يُبنى من المواضيع المنشورة فعلًا حتى لا يُسأل الدارس في موضوع لم يقرأه.</span>'
            '<span class="en">The full question bank and mock exams follow in batches once the topic pages are complete, because each mock is built only from topics already published.</span></p></section>']
    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحان CPA: البنية والاستعداد — إتقان CPA', 'CPA Exam section formats, item counts, content weights and timing strategy.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M32 12l14 6v12c0 10-6 18-14 22-8-4-14-12-14-22V18z" fill="#7c3aed"/>'
            '<path d="M25 33l5 5 10-11" fill="none" stroke="#f6b73c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cpa.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/part3.html', '/disc.html', '/part4.html', '/part5.html', '/part6.html', '/coverage.html', '/plan.html', '/exams.html', '/mock.html', '/progress.html', '/glossary.html', '/cards.html', '/faq.html']
    for p in PARTS:
        for s in p['sections']:
            for t in s['topics']:
                if published(t[0]): urls.append('/%s.html' % t[0])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' % (SITE, u, '1.0' if u == '/' else '0.8'))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    b404 = ['<h1><span class="ar">الصفحة غير موجودة</span><span class="en">Page not found</span></h1>',
            '<p><a href="index.html"><span class="ar">ارجع للصفحة الرئيسية</span><span class="en">Back to the home page</span></a></p>']
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        B.page('404 — إتقان CPA', 'Page not found', SITE + '/', ''.join(b404)))
    print('misc ok')

if __name__ == '__main__':
    gen_index()
    for p in PARTS: gen_part(p)
    gen_disc(); gen_plan(); gen_exams(); gen_misc()
