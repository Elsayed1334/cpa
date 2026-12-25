import re
src = open('/downloads/cia/make_cards.py', encoding='utf-8').read()

src = src.replace("SITE = 'https://cia.itqan-ifrs.com'", "SITE = 'https://cpa.itqan-ifrs.com'")
src = src.replace("import build as B\nimport make_extra as X", "import build as B\nimport subprocess")

# local pdf helper
src = src.replace("def esc(t):", '''def pdf_from(html_name, pdf_name):
    src_p = os.path.join(ROOT, html_name)
    out = os.path.join(ROOT, 'pdfs', pdf_name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
                    '--no-pdf-header-footer', '--print-to-pdf=' + out, 'file://' + src_p],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('pdf', pdf_name, os.path.getsize(out) if os.path.exists(out) else 'missing')


def esc(t):''', 1)
src = src.replace("X.pdf_from('cards.html', 'cards.pdf')", "pdf_from('cards.html', 'cards.pdf')")

# part chips -> six sections
old_chips = src[src.index("    body.append('<div class=\"cbar\" id=\"qparts\">"):]
old_chips = old_chips[:old_chips.index("\n")+1]
names = [(1, 'AUD'), (2, 'FAR'), (3, 'REG'), (4, 'BAR'), (5, 'ISC'), (6, 'TCP')]
chips = ("    body.append('<div class=\"cbar\" id=\"qparts\"><button class=\"chip qp on\" type=\"button\" data-p=\"0\">"
         "<span class=\"ar\">من كل الأقسام</span><span class=\"en\">All sections</span></button>'\n")
for n, nm in names:
    chips += ("                '<button class=\"chip qp\" type=\"button\" data-p=\"%d\">"
              "<span class=\"ar\">%s</span><span class=\"en\">%s</span></button>'\n" % (n, nm, nm))
chips += "                )\n"
src = src.replace(old_chips, chips)

src = src.replace("var parts=[1,2,3]", "var parts=[1,2,3,4,5,6]")
src = src.replace("window.CIA_TERMS", "window.CPA_TERMS")
src = src.replace("var TERMS=window.CIA_TERMS||[];", "var TERMS=window.CPA_TERMS||[];")
src = src.replace("'cia-cards'", "'cpa-cards'")
src = src.replace("'cia-qhist'", "'cpa-qhist'")
src = src.replace("'بطاقات المراجعة والاختبار السريع — إتقان CIA'", "'بطاقات المراجعة والاختبار السريع — إتقان CPA'")
src = src.replace("'بطاقات مصطلحات CIA عربي/إنجليزي واختبار سريع من عشرة أسئلة بإجابات مشروحة، يعمل في المتصفح بلا حساب.'",
                  "'بطاقات مصطلحات CPA عربي/إنجليزي واختبار سريع من عشرة أسئلة بإجابات مشروحة، يعمل في المتصفح بلا حساب.'")

open('/downloads/cpa/make_cards.py', 'w', encoding='utf-8').write(src)
for probe in ['cpa.itqan', 'CPA_TERMS', 'cpa-cards', 'pdf_from', '[1,2,3,4,5,6]', 'CIA', 'make_extra']:
    print(probe, src.count(probe))
