# -*- coding: utf-8 -*-
"""صفحة التقدم المحلي + علامة «مقروء» على صفحات المواضيع."""
import os, sys, json, glob, html, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS as TP

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

PARTS = {p['n']: (p['ar'], p['en']) for p in TP}
SLUG_PART = {}
for _p in TP:
    for _s in _p['sections']:
        for _t in _s['topics']:
            SLUG_PART[_t[0]] = _p['n']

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
                qn = 0
                qf = os.path.join(ROOT, 'data', 'qbank', slug + '.json')
                if os.path.exists(qf):
                    qn = len(json.load(open(qf, encoding='utf-8'))['questions'])
                out.append({'slug': slug, 'part': p['n'], 'ar': d['ar']['title'], 'en': d['en']['title'], 'n': qn})
    return out

STYLE = '''<style>
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:16px 0 8px}
.kpi{background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:12px 14px}
.kpi .v{font-size:26px;font-weight:800;color:var(--navy);line-height:1.2}
.kpi .k{font-size:13.5px;color:#5b6b7b;margin-top:2px}
.bar{background:#e8eef2;border-radius:99px;height:12px;overflow:hidden;margin:8px 0 4px}
.bar i{display:block;height:100%;background:#14b8a6;border-radius:99px}
.tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.tbl th,.tbl td{padding:7px 9px;border-bottom:1px solid var(--line);text-align:right}
html[lang=en] .tbl th,html[lang=en] .tbl td{text-align:left}
.tbl th{background:#f4f7f9;font-weight:800;font-size:13.5px}
.ok{color:#0b6b4f;font-weight:800}
.bad{color:#b42318;font-weight:800}
.mut{color:#7a8794}
.pbtn{background:#fff;border:1.5px solid var(--line);border-radius:99px;padding:8px 16px;font-size:14px;font-weight:700;color:#b42318;cursor:pointer}
@media print{.kpis,.bar{display:none}}
</style>'''

JS = '''
<script>
(function(){
  var RES='cpa-mock-results', HIST='cpa-qhist', READ='cpa-read';
  function load(k,d){try{var v=JSON.parse(localStorage.getItem(k)||'null');return v===null?d:v}catch(e){return d}}
  var results=load(RES,[]), qhist=load(HIST,{}), read=load(READ,{});
  var TOPICS=window.CPA_TOPICS||[];
  function L(x){return '<span dir="ltr" style="unicode-bidi:isolate">'+x+'</span>';}

  var PMAP=window.CPA_PARTMAP||{};
  function partOf(slug){return PMAP[slug]||1;}
  function qacc(slug){
    var c=0,n=0,k;
    for(k in qhist){ if(k.indexOf(slug+'#')===0){ c+=(qhist[k].c||0); n+=(qhist[k].n||0); } }
    return {c:c,n:n,pct:n?Math.round(c/n*100):null};
  }
  function bestFor(part){
    var best=null;
    results.forEach(function(r){ if(r.part===part && (best===null || r.pct>best)) best=r.pct; });
    return best;
  }
  function lastFor(part){
    var last=null;
    results.forEach(function(r){ if(r.part===part && (last===null || r.ts>last.ts)) last=r; });
    return last;
  }
  var readCount=0, answered=0, answeredCorrect=0, k;
  TOPICS.forEach(function(t){ if(read[t.slug]) readCount++; });
  for(k in qhist){ answered+=(qhist[k].n||0); answeredCorrect+=(qhist[k].c||0); }

  // KPI
  var kpi=[];
  kpi.push(['<span class="ar">مواضيع مقروءة</span><span class="en">Topics read</span>', L(readCount+' / '+TOPICS.length)]);
  kpi.push(['<span class="ar">محاولات المحاكي</span><span class="en">Mock attempts</span>', String(results.length)]);
  kpi.push(['<span class="ar">دقة الأسئلة</span><span class="en">Question accuracy</span>', answered?Math.round(answeredCorrect/answered*100)+'%':'—']);
  kpi.push(['<span class="ar">أسئلة أُجبت</span><span class="en">Questions answered</span>', String(answered)]);
  document.getElementById('kpis').innerHTML = kpi.map(function(x){
    return '<div class="kpi"><div class="v">'+x[1]+'</div><div class="k">'+x[0]+'</div></div>';}).join('');

  // per part
  var out=[];
  [1,2,3].forEach(function(p){
    var ts=TOPICS.filter(function(t){return t.part===p;});
    var rd=ts.filter(function(t){return read[t.slug];}).length;
    var pct=ts.length?Math.round(rd/ts.length*100):0;
    var best=bestFor(p), last=lastFor(p);
    var head='<h3><span class="ar">'+ (p===1?'الجزء الأول':p===2?'الجزء الثاني':'الجزء الثالث') +'</span><span class="en">Part '+p+'</span></h3>';
    var summ='<div class="calc">'+
      '<div class="cl"><span><span class="ar">المواضيع المقروءة</span><span class="en">Topics read</span></span><b>'+L(rd+' / '+ts.length)+'</b></div>'+
      '<div class="cl"><span><span class="ar">أفضل نتيجة محاكي</span><span class="en">Best mock score</span></span><b>'+(best===null?'—':L(best+'%'))+'</b></div>'+
      '<div class="cl"><span><span class="ar">آخر محاولة</span><span class="en">Last attempt</span></span><b>'+(last? L(new Date(last.ts).toLocaleDateString() + ' — ' + last.pct + '%') : '—')+'</b></div></div>'+
      '<div class="bar"><i style="width:'+pct+'%"></i></div>';
    var rows=ts.map(function(t){
      var a=qacc(t.slug);
      var st=read[t.slug]?'<span class="ok">✔</span>':'<span class="mut">—</span>';
      var acc=a.pct===null?'<span class="mut">—</span>':(a.pct>=75?'<span class="ok">'+L(a.pct+'%')+'</span>':'<span class="bad">'+L(a.pct+'%')+'</span>');
      return '<tr><td><a href="'+t.slug+'.html"><span class="ar">'+t.ar+'</span><span class="en">'+t.en+'</span></a></td>'+
             '<td>'+st+'</td><td>'+L(a.n)+'</td><td>'+acc+'</td></tr>';
    }).join('');
    out.push('<section class="sec">'+head+summ+
      '<div class="tw"><table class="tbl"><thead><tr>'+
      '<th><span class="ar">الموضوع</span><span class="en">Topic</span></th>'+
      '<th><span class="ar">مقروء</span><span class="en">Read</span></th>'+
      '<th><span class="ar">أسئلة أُجبت</span><span class="en">Answered</span></th>'+
      '<th><span class="ar">الدقة</span><span class="en">Accuracy</span></th>'+
      '</tr></thead><tbody>'+rows+'</tbody></table></div></section>');
  });
  document.getElementById('parts').innerHTML = out.join('');

  // history
  var h=[];
  results.slice().sort(function(a,b){return b.ts-a.ts;}).forEach(function(r){
    var d=new Date(r.ts);
    var pass=r.pct>=75?'<span class="ok">✔</span>':'<span class="bad">✘</span>';
    h.push('<tr><td>'+d.toLocaleDateString()+' '+d.toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'})+'</td>'+
      '<td>'+r.part+'</td><td>'+L(r.correct+' / '+r.total)+'</td><td>'+L(r.pct+'%')+'</td><td>'+pass+'</td></tr>');
  });
  document.getElementById('hist').innerHTML = h.length ? '<div class="tw"><table class="tbl"><thead><tr>'+
    '<th><span class="ar">التاريخ</span><span class="en">Date</span></th>'+
    '<th><span class="ar">الجزء</span><span class="en">Part</span></th>'+
    '<th><span class="ar">الصحيح</span><span class="en">Correct</span></th>'+
    '<th>%</th><th><span class="ar">نجاح</span><span class="en">Pass</span></th>'+
    '</tr></thead><tbody>'+h.join('')+'</tbody></table></div>'
    : '<div class="note"><span class="ar">لا توجد محاولات محاكي محفوظة على هذا المتصفح بعد. ابدأ من <a href="mock.html">المحاكي</a>.</span><span class="en">No saved mock attempts in this browser yet. Start from the <a href="mock.html">mock exam</a>.</span></div>';

  // weak domains
  var agg={};
  results.forEach(function(r){ var d=r.dom||{}; for(var kk in d){ if(!agg[kk]) agg[kk]={c:0,n:0}; agg[kk].c+=d[kk].c||0; agg[kk].n+=d[kk].n||0; } });
  var arr=Object.keys(agg).map(function(kk){ return {name:kk, c:agg[kk].c, n:agg[kk].n, pct:agg[kk].n?Math.round(agg[kk].c/agg[kk].n*100):0}; });
  arr.sort(function(a,b){return a.pct-b.pct;});
  document.getElementById('weak').innerHTML = arr.length ? '<div class="tw"><table class="tbl"><thead><tr>'+
    '<th><span class="ar">المجال</span><span class="en">Domain</span></th>'+
    '<th><span class="ar">الصحيح</span><span class="en">Correct</span></th><th>%</th></tr></thead><tbody>'+
    arr.map(function(a){ return '<tr><td>'+a.name+'</td><td>'+L(a.c+' / '+a.n)+'</td><td>'+(a.pct>=75?'<span class="ok">'+L(a.pct+'%')+'</span>':'<span class="bad">'+L(a.pct+'%')+'</span>')+'</td></tr>'; }).join('')+
    '</tbody></table></div><p class="mut"><span class="ar">المجالات الأقل من ٧٥٪ هي أولويات المراجعة القادمة.</span><span class="en">Domains below 75% are the next revision priorities.</span></p>'
    : '<div class="note"><span class="ar">تظهر هنا نتائج المجالات بعد أول محاولة محاكي.</span><span class="en">Domain results appear here after your first mock attempt.</span></div>';

  // reset
  var b=document.getElementById('reset'), armed=false;
  b.onclick=function(){
    if(!armed){ armed=true;
      b.querySelector('.ar').textContent='تأكيد المسح؟ اضغط مرة أخرى';
      b.querySelector('.en').textContent='Confirm erase? Click again';
      setTimeout(function(){ armed=false;
        b.querySelector('.ar').textContent='مسح كل بيانات التقدم';
        b.querySelector('.en').textContent='Erase all progress data'; },6000);
      return; }
    try{ localStorage.removeItem(RES); localStorage.removeItem(HIST); localStorage.removeItem(READ); }catch(e){}
    location.reload();
  };
})();
</script>'''

def gen_progress():
    ts = topics()
    data = json.dumps([{'slug': t['slug'], 'part': t['part'], 'ar': t['ar'], 'en': t['en'], 'n': t['n']} for t in ts], ensure_ascii=False)
    body = []
    body.append(STYLE)
    body.append('<h1><span class="ar">تقدمي</span><span class="en">My progress</span></h1>')
    body.append('<p class="sub"><span class="ar">كل ما تقرأه وتجيب عنه يُحفظ في متصفحك أنت فقط، بلا حساب وبلا إرسال بيانات. هذه الصفحة تجمع حالة المواضيع، ونتائج المحاكي، وأضعف المجالات.</span>'
                '<span class="en">What you read and answer is stored only in your own browser, with no account and nothing sent anywhere. This page brings together topic status, mock results and your weakest domains.</span></p>')
    body.append('<div class="note"><span class="ar">علّم أي موضوع كمقروء من أعلى صفحته، ثم ارجع هنا لتتابع نسبة الإنجاز لكل جزء.</span>'
                '<span class="en">Mark any topic as read from the top of its page, then come back here to track completion per part.</span></div>')
    body.append('<div class="kpis" id="kpis"></div>')
    body.append('<div id="parts"></div>')
    body.append('<section class="sec"><h2><span class="ar">سجل المحاكي</span><span class="en">Mock exam history</span></h2><div id="hist"></div></section>')
    body.append('<section class="sec"><h2><span class="ar">أضعف المجالات</span><span class="en">Weakest domains</span></h2><div id="weak"></div></section>')
    body.append('<section class="sec"><h2><span class="ar">بياناتك</span><span class="en">Your data</span></h2>'
                '<p><span class="ar">تُحفظ البيانات محليًا في هذا المتصفح فقط. مسحها يعني فقدان السجل — لا يمكن استرجاعه.</span>'
                '<span class="en">Data is stored locally in this browser only. Erasing it loses the history permanently.</span></p>'
                '<p><button class="pbtn" id="reset" type="button"><span class="ar">مسح كل بيانات التقدم</span><span class="en">Erase all progress data</span></button></p></section>')
    body.append('<script>window.CPA_PARTMAP=' + json.dumps(SLUG_PART, ensure_ascii=False) + ';</script>')
    body.append('<script>window.CPA_TOPICS=' + data + ';</script>')
    body.append(JS)
    out = B.page('تقدمي — إتقان CPA', 'متابعة تقدمك في دراسة CPA: المواضيع المقروءة، نتائج المحاكي، وأضعف المجالات — محفوظة في متصفحك.', SITE + '/progress.html', ''.join(body))
    open(os.path.join(ROOT, 'progress.html'), 'w', encoding='utf-8').write(out)
    print('progress.html', os.path.getsize(os.path.join(ROOT, 'progress.html')))

NAV_LINK_TOP = '<a class="l" href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a>'
NAV_LINK_FOOT = '<a href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a>'

def patch_pages():
    """يضيف علامة القراءة إلى صفحات المواضيع ورابط الصفحة إلى التنقل في كل الصفحات."""
    n_mark = n_nav = 0
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        base = os.path.basename(f)
        s = open(f, encoding='utf-8').read()
        orig = s
        if re.match(r'^[afrbit]-\d\d\.html$', base) and 'id="rdbar"' not in s:
            slug = base[:-5]
            mark = B.read_mark(slug)
            if '<div class="printfoot">' in s:
                s = s.replace('<div class="printfoot">', mark + '<div class="printfoot">', 1)
                n_mark += 1
        if 'class="l" href="progress.html"' not in s:
            s = s.replace('<a class="l" href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>',
                          '<a class="l" href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>' + NAV_LINK_TOP, 1)
            s = s.replace('<a href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>',
                          '<a href="mock.html"><span class="ar">محاكي</span><span class="en">Mock</span></a>' + NAV_LINK_FOOT, 1)
        if s != orig:
            open(f, 'w', encoding='utf-8').write(s)
            n_nav += 1
    print('pages patched', n_nav, 'read-marks added', n_mark)

if __name__ == '__main__':
    gen_progress()
    patch_pages()
