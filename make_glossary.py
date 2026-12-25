# -*- coding: utf-8 -*-
"""صفحة المصطلحات عربي/إنجليزي + PDF لموقع CPA."""
import os, sys, json, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'


def esc(t):
    return html.escape(str(t), quote=False)


def ad(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))


STYLE = '''<style>
.gsearch{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0 10px}
.gsearch input{flex:1 1 260px;padding:10px 14px;border:1.5px solid var(--line);border-radius:99px;font-size:15px;font-family:inherit}
.gsearch .chip{cursor:pointer}
.gsearch .chip.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.gt{width:100%;border-collapse:collapse;font-size:14.5px}
.gt th,.gt td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top;text-align:right}
html[lang=en] .gt th,html[lang=en] .gt td{text-align:left}
.gt th{background:#f4f7f9;font-weight:800;font-size:13.5px}
.gt .term{font-weight:800;color:var(--navy);white-space:nowrap}
.gt .en{color:#5b6b7b;white-space:nowrap;font-weight:700}
.gt tr.hide{display:none}
.gcount{color:#7a8794;font-size:13.5px;margin:4px 0 10px}
@media print{.gsearch,.gcount{display:none}.gt tr.hide{display:table-row}}
</style>'''

JS = '''
<script>
(function(){
  var rows=[].slice.call(document.querySelectorAll('.gt tbody tr'));
  var q=document.getElementById('gq'), chips=[].slice.call(document.querySelectorAll('.gchip')), cat='all';
  function apply(){
    var s=(q.value||'').trim().toLowerCase(), n=0;
    rows.forEach(function(r){
      var okc = (cat==='all' || r.getAttribute('data-c')===cat);
      var okt = !s || r.textContent.toLowerCase().indexOf(s)>-1;
      var show = okc && okt;
      r.classList.toggle('hide', !show);
      if(show) n++;
    });
    [].forEach.call(document.querySelectorAll('.gcount-v'), function(e){ e.textContent=n; });
    document.querySelectorAll('.tw').forEach(function(w){
      var any = [].slice.call(w.querySelectorAll('tbody tr')).some(function(r){ return !r.classList.contains('hide'); });
      w.style.display = any ? '' : 'none';
    });
  }
  q.addEventListener('input', apply);
  chips.forEach(function(c){ c.addEventListener('click', function(){
    chips.forEach(function(x){ x.classList.remove('on'); });
    c.classList.add('on'); cat=c.getAttribute('data-k'); apply();
  }); });
  apply();
})();
</script>'''


def pdf_from(html_name, pdf_name):
    src = os.path.join(ROOT, html_name)
    out = os.path.join(ROOT, 'pdfs', pdf_name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
                    '--no-pdf-header-footer', '--print-to-pdf=' + out,
                    'file://' + src], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('pdf', pdf_name, os.path.getsize(out) if os.path.exists(out) else 'missing')


def gen_glossary():
    d = json.load(open(os.path.join(ROOT, 'data', 'glossary.json'), encoding='utf-8'))
    cats, terms = d['cats'], d['terms']
    body = []
    body.append(STYLE)
    body.append('<h1><span class="ar">قاموس مصطلحات CPA</span><span class="en">CPA glossary</span></h1>')
    body.append('<p class="sub"><span class="ar">%s مصطلحًا أساسيًا في أقسام CPA الستة: التدقيق، والمحاسبة والتقارير، والضريبة والقانون، والتحليل والتقييم، والنظم والأمن، والتخطيط الضريبي. عربي وإنجليزي مع تعريف موجز لكل مصطلح. ابحث بأي لغة أو رشّح بالقسم.</span>'
                '<span class="en">%d core terms across the six CPA sections: auditing, accounting and reporting, tax and law, analysis and valuation, systems and security, and tax planning. Arabic and English with a short definition of each. Search in either language or filter by section.</span></p>'
                % (ad(len(terms)), len(terms)))
    body.append('<div class="gsearch"><input id="gq" type="search" placeholder="ابحث عن مصطلح… / Search a term…" aria-label="search glossary">'
                + ''.join('<button class="chip gchip%s" type="button" data-k="%s"><span class="ar">%s</span><span class="en">%s</span></button>'
                          % (' on' if i == 0 else '', 'all' if i == 0 else c['k'],
                             'الكل' if i == 0 else esc(c['ar']), 'All' if i == 0 else esc(c['en']))
                          for i, c in enumerate([{'k': 'all', 'ar': '', 'en': ''}] + cats))
                + '<a class="chip" href="pdfs/glossary.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>')
    body.append('<p class="gcount"><span class="ar">عدد المصطلحات المعروضة: <b class="gcount-v">%s</b></span>'
                '<span class="en">Terms shown: <b class="gcount-v">%d</b></span></p>' % (ad(len(terms)), len(terms)))
    for c in cats:
        rows = [t for t in terms if t['c'] == c['k']]
        if not rows:
            continue
        body.append('<h2 id="c-%s"><span class="ar">%s</span><span class="en">%s</span></h2>' % (c['k'], esc(c['ar']), esc(c['en'])))
        body.append('<div class="tw"><table class="gt" id="gt-%s"><thead><tr>'
                    '<th><span class="ar">المصطلح</span><span class="en">Term</span></th>'
                    '<th><span class="ar">بالإنجليزية</span><span class="en">English</span></th>'
                    '<th><span class="ar">التعريف</span><span class="en">Definition</span></th></tr></thead><tbody>' % c['k'])
        for t in rows:
            body.append('<tr data-c="%s"><td class="term">%s</td><td class="en">%s</td><td><span class="ar">%s</span><span class="en">%s</span></td></tr>'
                        % (c['k'], esc(t['a']), esc(t['e']), esc(t['da']), esc(t['de'])))
        body.append('</tbody></table></div>')
    body.append(JS)
    out = B.page('قاموس مصطلحات CPA عربي وإنجليزي — إتقان CPA',
                 'قاموس مصطلحات CPA: تعريف عربي وإنجليزي لأكثر من ٤٠ مصطلحًا في التدقيق والمحاسبة والضريبة والقانون والتحليل والنظم.',
                 SITE + '/glossary.html', ''.join(body))
    p = os.path.join(ROOT, 'glossary.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('glossary.html', os.path.getsize(p), 'terms', len(terms))
    pdf_from('glossary.html', 'glossary.pdf')


if __name__ == '__main__':
    gen_glossary()
