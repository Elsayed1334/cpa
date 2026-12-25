import re
src = open('/downloads/cia/make_mock.py', encoding='utf-8').read()

src = src.replace("SITE = 'https://cia.itqan-ifrs.com'", "SITE = 'https://cpa.itqan-ifrs.com'")

old_meta = re.search(r"PART_META = \{.*?\n\}\n", src, re.S).group(0)
new_meta = """PART_META = {
    1: {'ar': 'AUD: التدقيق والتأكيد', 'en': 'AUD: Auditing and Attestation'},
    2: {'ar': 'FAR: المحاسبة المالية والتقارير', 'en': 'FAR: Financial Accounting and Reporting'},
    3: {'ar': 'REG: الضريبة والتنظيم', 'en': 'REG: Taxation and Regulation'},
    4: {'ar': 'BAR: تحليل الأعمال والتقارير', 'en': 'BAR: Business Analysis and Reporting'},
    5: {'ar': 'ISC: نظم المعلومات والرقابة', 'en': 'ISC: Information Systems and Controls'},
    6: {'ar': 'TCP: الامتثال والتخطيط الضريبي', 'en': 'TCP: Tax Compliance and Planning'},
}
"""
src = src.replace(old_meta, new_meta)

src = src.replace("var META = {1:{q:125,min:150},2:{q:100,min:120},3:{q:100,min:120}};",
                  "var META = {1:{q:100},2:{q:100},3:{q:100},4:{q:100},5:{q:100},6:{q:100}};")

start = src.index("[1,2,3].map(function(n){")
end = src.index("\n", start) + 1
new_chip = ("        [1,2,3,4,5,6].map(function(n){ return '<button class=\"chip'+(n===p?' on':'')+'\" data-p=\"'+n+'\">'"
            "+META[n].q+' · '+PART_NAME[n]+'</button>'; }).join('') +\n")
src = src[:start] + new_chip + src[end:]

src = src.replace("  var state = null, timer = null;",
                  "  var PART_NAME = {1:'AUD',2:'FAR',3:'REG',4:'BAR',5:'ISC',6:'TCP'};\n  var state = null, timer = null;")
src = src.replace("left:META[p].min*60", "left:Math.round(n*1.2)*60")

src = src.replace("pass:'تقدير النجاح (٦٠٠ من ٧٥٠ يعادل ~٧٥٪)'", "pass:'النتيجة تقديرية على بنك أسئلتنا'")
src = src.replace("pass:'Pass estimate (600 of 750 is roughly 75%)'", "pass:'The score is an estimate on our own bank'")

src = src.replace("'cia-mock-attempt', RES = 'cia-mock-results', HIST = 'cia-qhist'",
                  "'cpa-mock-attempt', RES = 'cpa-mock-results', HIST = 'cpa-qhist'")

old_sub = src[src.index("    body.append('<p class=\"sub\"><span class=\"ar\">امتحان تدريبي"):]
old_sub = old_sub[:old_sub.index("</p>')") + len("</p>')")]
new_sub = ("    body.append('<p class=\"sub\"><span class=\"ar\">محاكي امتحان CPA بالوقت على الأقسام الستة: AUD وFAR وREG وBAR وISC وTCP. "
           "يبدأ بكل أسئلة القسم المتاحة في بنكنا، بمعدل دقيقة و١٢ ثانية للسؤال، مع تنقّل وعلامات مراجعة وخريطة أسئلة، "
           "ثم تحليل النتيجة بحسب المجالات ومراجعة كل إجابة بشرحها. الأسئلة من تأليفنا على بنود المنهج، والنتيجة تقديرية ولا تعني نتيجة رسمية.</span>'\n"
           "                '<span class=\"en\">A timed CPA practice simulator across the six sections: AUD, FAR, REG, BAR, ISC and TCP. "
           "It runs every available question in our bank for the chosen section at 1.2 minutes a question, with navigation, review flags and a question map, "
           "then a domain breakdown and a full explained review. The questions are our own, written to the syllabus, and the score is an estimate rather than an official result.</span></p>')")
src = src.replace(old_sub, new_sub)

src = src.replace("B.page('محاكي امتحان CIA بالوقت — إتقان CIA',", "B.page('محاكي امتحان CPA بالوقت — إتقان CPA',")
src = src.replace("'محاكي امتحان CIA تدريبي بالوقت مع تحليل النتيجة بحسب المجالات ومراجعة كل إجابة.',",
                  "'محاكي امتحان CPA تدريبي بالوقت على الأقسام الستة مع تحليل النتيجة بحسب المجالات ومراجعة كل إجابة.',")

open('/downloads/cpa/make_mock.py', 'w', encoding='utf-8').write(src)
for probe in ['cpa.itqan', 'PART_NAME', 'Math.round(n*1.2)', 'cpa-mock-attempt', '[1,2,3,4,5,6]', 'CIA', 'cia.itqan']:
    print(probe, src.count(probe))
