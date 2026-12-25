# -*- coding: utf-8 -*-
"""ينشئ صفحة محاكي الامتحان (mock.html) لكل جزء: مؤقت، تنقل، علم، تحليل نتائج بحسب المجالات."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

PART_META = {
    1: {'ar': 'AUD: التدقيق والتأكيد', 'en': 'AUD: Auditing and Attestation'},
    2: {'ar': 'FAR: المحاسبة المالية والتقارير', 'en': 'FAR: Financial Accounting and Reporting'},
    3: {'ar': 'REG: الضريبة والتنظيم', 'en': 'REG: Taxation and Regulation'},
    4: {'ar': 'BAR: تحليل الأعمال والتقارير', 'en': 'BAR: Business Analysis and Reporting'},
    5: {'ar': 'ISC: نظم المعلومات والرقابة', 'en': 'ISC: Information Systems and Controls'},
    6: {'ar': 'TCP: الامتثال والتخطيط الضريبي', 'en': 'TCP: Tax Compliance and Planning'},
}

JS = r"""
(function(){
  var META = {1:{q:100},2:{q:100},3:{q:100},4:{q:100},5:{q:100},6:{q:100}};
  var T = {
    ar:{start:'ابدأ الامتحان', part:'اختر الجزء', count:'عدد الأسئلة', time:'الوقت المتبقي', q:'سؤال',
        next:'التالي', prev:'السابق', flag:'علّم للمراجعة', unflag:'إلغاء التعليم', submit:'تسليم وإنهاء',
        palette:'خريطة الأسئلة', answered:'مجاب', unanswered:'غير مجاب', flagged:'معلّم',
        result:'النتيجة', correct:'صحيح', wrong:'خطأ', pct:'النسبة', pass:'النتيجة تقديرية على بنك أسئلتنا',
        byDomain:'التحليل بحسب المجال', review:'مراجعة الإجابات', yourAnswer:'إجابتك', right:'الصحيح',
        explain:'الشرح', again:'امتحان جديد', used:'الوقت المستغرق', bank:'بنك الأسئلة المتاح',
        note:'هذا محاكي تدريبي: الأسئلة من تأليفنا على بنود المنهج، وليست أسئلة امتحان حقيقية. النتيجة تقديرية ولا تعني نتيجة رسمية.',
        short:'بنك الأسئلة الحالي أقل من عدد أسئلة الامتحان، فسيُستخدم كل المتاح في هذا الجزء.',
        saved:'تم حفظ النتيجة في متصفحك', notime:'انتهى الوقت — تم التسليم تلقائيًا',
        resume:'لديك محاولة غير مكتملة، هل تريد استكمالها؟', yes:'استكمال', no:'محاولة جديدة',
        skip:'تخطي'},
    en:{start:'Start the exam', part:'Choose the part', count:'Questions', time:'Time left', q:'Question',
        next:'Next', prev:'Previous', flag:'Flag for review', unflag:'Unflag', submit:'Submit and finish',
        palette:'Question map', answered:'Answered', unanswered:'Unanswered', flagged:'Flagged',
        result:'Your result', correct:'Correct', wrong:'Wrong', pct:'Percentage', pass:'The score is an estimate on our own bank',
        byDomain:'Breakdown by domain', review:'Answer review', yourAnswer:'Your answer', right:'Correct answer',
        explain:'Explanation', again:'New exam', used:'Time used', bank:'Questions available',
        note:'This is a practice simulator: questions are our own, written to the syllabus. They are not real exam items, and the score is an estimate, not an official result.',
        short:'The current bank is smaller than the real exam, so every available question in this part is used.',
        saved:'Result saved in your browser', notime:'Time is up - submitted automatically',
        resume:'You have an unfinished attempt. Continue it?', yes:'Continue', no:'Start new',
        skip:'Skip'},
  };
  function L(){ return document.documentElement.lang === 'en' ? 'en' : 'ar'; }
  function t(k){ return T[L()][k]; }
  function esc(s){ return String(s==null?'':s).replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c];}); }
  function txt(o){ return o ? (o[L()] || o.ar || o.en || '') : ''; }

  var PART_NAME = {1:'AUD',2:'FAR',3:'REG',4:'BAR',5:'ISC',6:'TCP'};
  var state = null, timer = null;
  var root = document.getElementById('mock');
  var KEY = 'cpa-mock-attempt', RES = 'cpa-mock-results', HIST = 'cpa-qhist';

  function loadBank(p, cb){
    if (window['BANK_P'+p]) return cb(window['BANK_P'+p]);
    var s = document.createElement('script');
    s.src = 'assets/bank-p'+p+'.js';
    s.onload = function(){ cb(window['BANK_P'+p] || []); };
    s.onerror = function(){ cb([]); };
    document.head.appendChild(s);
  }
  function shuffle(a){ for (var i=a.length-1;i>0;i--){ var j=Math.floor(Math.random()*(i+1)); var x=a[i]; a[i]=a[j]; a[j]=x; } return a; }
  function fmt(sec){ var m=Math.floor(sec/60), s=sec%60; return (m<10?'0':'')+m+':'+(s<10?'0':'')+s; }

  function intro(){
    var p = state ? state.part : 1;
    root.innerHTML =
      '<div class="sec"><h2><span class="ar">إعداد المحاكي</span><span class="en">Simulator setup</span></h2>' +
      '<div class="chips" id="partpick">' +
                [1,2,3,4,5,6].map(function(n){ return '<button class="chip'+(n===p?' on':'')+'" data-p="'+n+'">'+META[n].q+' · '+PART_NAME[n]+'</button>'; }).join('') +
      '</div>' +
      '<p class="sub" id="banknote"></p>' +
      '<p><button class="chip on" id="go">'+t('start')+'</button></p>' +
      '<div class="note">'+t('note')+'</div></div>';
    document.querySelectorAll('#partpick .chip').forEach(function(b){
      b.onclick = function(){ state = {part:+b.dataset.p}; intro(); };
    });
    var note = document.getElementById('banknote');
    loadBank(p, function(bank){
      var need = META[p].q;
      note.textContent = t('bank') + ': ' + bank.length + ' / ' + need + (bank.length < need ? ' — ' + t('short') : '');
      document.getElementById('go').onclick = function(){ start(p, bank, Math.min(need, bank.length)); };
    });
  }

  function start(p, bank, n){
    var qs = shuffle(bank.slice()).slice(0, n);
    state = {part:p, qs:qs, ans:new Array(qs.length).fill(null), flag:new Array(qs.length).fill(false),
             i:0, left:Math.round(n*1.2)*60, started:Date.now(), done:false};
    try{ localStorage.setItem(KEY, JSON.stringify(state)); }catch(e){}
    run();
  }

  function save(){ try{ localStorage.setItem(KEY, JSON.stringify(state)); }catch(e){} }

  function run(){
    if (timer) clearInterval(timer);
    timer = setInterval(function(){
      if (!state || state.done) return;
      state.left--;
      var el = document.getElementById('clock');
      if (el) el.textContent = fmt(state.left);
      if (state.left <= 0){ clearInterval(timer); submit(true); }
    }, 1000);
    render();
  }

  function render(){
    var q = state.qs[state.i];
    var pal = state.qs.map(function(_, k){
      var cls = 'pal' + (state.ans[k]!=null?' ans':'') + (state.flag[k]?' flag':'') + (k===state.i?' cur':'');
      return '<button class="'+cls+'" data-k="'+k+'">'+(k+1)+'</button>';
    }).join('');
    var opts = q.o.map(function(o, k){
      var sel = state.ans[state.i]===k ? ' sel' : '';
      return '<button class="opt'+sel+'" data-o="'+k+'"><b>'+'ABCD'[k]+')</b> '+esc(txt(o))+'</button>';
    }).join('');
    root.innerHTML =
      '<div class="mbar"><span class="clock">⏱ <b id="clock">'+fmt(state.left)+'</b></span>' +
      '<span class="prog">'+t('q')+' '+(state.i+1)+' / '+state.qs.length+'</span>' +
      '<span class="prog">'+t('answered')+': '+state.ans.filter(function(x){return x!=null;}).length+'</span>' +
      '<button class="chip" id="fin">'+t('submit')+'</button></div>' +
      '<div class="sec"><div class="qtext">'+esc(txt(q.q))+'</div><div class="opts">'+opts+'</div>' +
      '<div class="mnav"><button class="chip" id="prev">'+t('prev')+'</button>' +
      '<button class="chip" id="flag">'+(state.flag[state.i]?t('unflag'):t('flag'))+'</button>' +
      '<button class="chip on" id="next">'+t('next')+'</button></div></div>' +
      '<div class="sec"><h3>'+t('palette')+'</h3><div class="palette">'+pal+'</div></div>';
    root.querySelectorAll('.opt').forEach(function(b){ b.onclick=function(){ state.ans[state.i]=+b.dataset.o; save(); render(); }; });
    root.querySelectorAll('.pal').forEach(function(b){ b.onclick=function(){ state.i=+b.dataset.k; render(); }; });
    document.getElementById('prev').onclick=function(){ if(state.i>0){state.i--; render();} };
    document.getElementById('next').onclick=function(){ if(state.i<state.qs.length-1){state.i++; render();} };
    document.getElementById('flag').onclick=function(){ state.flag[state.i]=!state.flag[state.i]; save(); render(); };
    var armed=false;
    var fin=document.getElementById('fin');
    fin.onclick=function(){ if(armed){ submit(false); return; }
      armed=true; fin.textContent=t('submit')+' — '+t('yes'); fin.classList.add('on');
      setTimeout(function(){ armed=false; if(document.getElementById('fin')){ document.getElementById('fin').textContent=t('submit'); } }, 6000); };
  }

  function submit(auto){
    if (!state || state.done) return;
    state.done = true;
    if (timer) clearInterval(timer);
    var used = Math.round((Date.now()-state.started)/1000);
    var correct = 0, dom = {};
    state.qs.forEach(function(q, k){
      var ok = state.ans[k] === q.a;
      if (ok) correct++;
      var key = txt(q.d);
      if (!dom[key]) dom[key] = {c:0, n:0};
      dom[key].n++; if (ok) dom[key].c++;
    });
    var pct = Math.round(correct / state.qs.length * 100);
    var rec = {ts:Date.now(), part:state.part, total:state.qs.length, correct:correct, pct:pct, seconds:used, dom:dom};
    try{
      var arr = JSON.parse(localStorage.getItem(RES)||'[]'); arr.push(rec); localStorage.setItem(RES, JSON.stringify(arr));
      var h = JSON.parse(localStorage.getItem(HIST)||'{}');
      state.qs.forEach(function(q,k){ var id=q.s+'#'+q.q.ar.slice(0,24); h[id]=h[id]||{c:0,n:0}; h[id].n++; if(state.ans[k]===q.a) h[id].c++; });
      localStorage.setItem(HIST, JSON.stringify(h));
      localStorage.removeItem(KEY);
    }catch(e){}
    result(rec, auto);
  }

  function result(rec, auto){
    var domRows = Object.keys(rec.dom).map(function(k){
      var d = rec.dom[k], p = Math.round(d.c/d.n*100);
      return '<tr><td>'+esc(k)+'</td><td>'+d.c+' / '+d.n+'</td><td>'+p+'%</td></tr>';
    }).join('');
    var rev = state.qs.map(function(q,k){
      var mine = state.ans[k], ok = mine===q.a;
      var opts = q.o.map(function(o,j){
        var mark = (j===q.a) ? '✔' : (j===mine ? '✘' : '·');
        var why = q.x && q.x[j] ? txt(q.x[j]) : '';
        return '<div class="revopt'+(j===q.a?' right':'')+(j===mine&&!ok?' wrong':'')+'">'+mark+' '+esc(txt(o))+(why?' — <span class="muted">'+esc(why)+'</span>':'')+'</div>';
      }).join('');
      return '<details class="rev"><summary>'+(k+1)+'. '+(ok?'✅':'❌')+' '+esc(txt(q.q))+'</summary>'+
             opts + '<div class="note"><b>'+t('explain')+':</b> '+esc(txt(q.w))+'</div></details>';
    }).join('');
    root.innerHTML =
      '<div class="sec"><h2>'+t('result')+'</h2>' +
      '<div class="calc"><div class="cl"><span>'+t('correct')+'</span><b>'+rec.correct+' / '+rec.total+'</b></div>' +
      '<div class="cl"><span>'+t('pct')+'</span><b>'+rec.pct+'%</b></div>' +
      '<div class="cl"><span>'+t('used')+'</span><b>'+fmt(rec.seconds)+'</b></div>' +
      '<div class="cl"><span>'+t('pass')+'</span><b>'+(rec.pct>=75?'✔':'✘')+'</b></div></div>' +
      (auto?'<div class="note">'+t('notime')+'</div>':'') +
      '<div class="note">'+t('saved')+'</div></div>' +
      '<div class="sec"><h3>'+t('byDomain')+'</h3><div class="tw"><table><thead><tr><th>'+t('byDomain')+'</th><th>'+t('correct')+'</th><th>%</th></tr></thead><tbody>'+domRows+'</tbody></table></div></div>' +
      '<div class="sec"><h3>'+t('review')+'</h3>'+rev+'</div>' +
      '<p><button class="chip on" id="again">'+t('again')+'</button> <a class="chip" href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a></p>';
    document.getElementById('again').onclick=function(){ try{localStorage.removeItem(KEY);}catch(e){} state=null; intro(); };
  }

  function boot(){
    var saved = null;
    try{ saved = JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){}
    if (saved && saved.qs && !saved.done && saved.left > 0){
      state = saved;
      root.innerHTML = '<div class="note">'+t('resume')+
        ' <button class="chip on" id="yes">'+t('yes')+'</button> <button class="chip" id="no">'+t('no')+'</button></div>';
      document.getElementById('yes').onclick=function(){ run(); };
      document.getElementById('no').onclick=function(){ try{localStorage.removeItem(KEY);}catch(e){} state={part:saved.part||1}; intro(); };
      return;
    }
    state = {part:1};
    intro();
  }
  document.addEventListener('click', function(e){ if (e.target && e.target.id==='lg'){ setTimeout(function(){ if(state && !state.done && state.qs) render(); else if (!state || !state.qs) intro(); }, 30); } });
  boot();
})();
"""

CSS = """
<style>
#mock .mbar{position:sticky;top:0;z-index:5;display:flex;gap:14px;align-items:center;flex-wrap:wrap;
  background:rgba(255,255,255,.92);backdrop-filter:blur(6px);border-bottom:1px solid rgba(0,0,0,.08);padding:10px 4px;margin-bottom:14px}
#mock .clock{font-weight:800;font-variant-numeric:tabular-nums}
#mock .prog{font-size:13px;opacity:.75}
#mock .qtext{font-weight:700;font-size:17px;line-height:1.9;margin:6px 0 14px}
#mock .opts{display:grid;gap:8px}
#mock .opt{text-align:start;background:rgba(0,0,0,.03);border:1px solid transparent;border-radius:12px;padding:11px 13px;
  font:inherit;line-height:1.8;cursor:pointer}
#mock .opt:hover{background:rgba(0,0,0,.06)}
#mock .opt.sel{background:rgba(21,94,117,.12);border-color:#155e75}
#mock .mnav{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
#mock .palette{display:flex;flex-wrap:wrap;gap:6px}
#mock .pal{width:38px;height:34px;border-radius:9px;border:1px solid rgba(0,0,0,.12);background:#fff;font:inherit;font-size:13px;cursor:pointer}
#mock .pal.ans{background:rgba(21,94,117,.15);border-color:#155e75}
#mock .pal.flag{box-shadow:inset 0 0 0 2px #d97706}
#mock .pal.cur{outline:2px solid #155e75;outline-offset:1px}
#mock .chip.on{background:#155e75;color:#fff;border-color:#155e75}
#mock .rev{background:rgba(0,0,0,.03);border-radius:12px;padding:10px 12px;margin:0 0 8px}
#mock .rev summary{cursor:pointer;font-weight:700;line-height:1.7}
#mock .revopt{padding:4px 0;line-height:1.7}
#mock .revopt.right{color:#0b6b4f;font-weight:700}
#mock .revopt.wrong{color:#b91c1c;text-decoration:line-through}
html[lang="ar"] #mock .opt, html[lang="ar"] #mock .qtext{text-align:right}
html[lang="en"] #mock .opt, html[lang="en"] #mock .qtext{text-align:left}
</style>
"""

def gen_mock():
    body = []
    body.append('<h1><span class="ar">محاكي الامتحان بالوقت</span><span class="en">Timed exam simulator</span></h1>')
    body.append('<p class="sub"><span class="ar">محاكي امتحان CPA بالوقت على الأقسام الستة: AUD وFAR وREG وBAR وISC وTCP. يبدأ بكل أسئلة القسم المتاحة في بنكنا، بمعدل دقيقة و١٢ ثانية للسؤال، مع تنقّل وعلامات مراجعة وخريطة أسئلة، ثم تحليل النتيجة بحسب المجالات ومراجعة كل إجابة بشرحها. الأسئلة من تأليفنا على بنود المنهج، والنتيجة تقديرية ولا تعني نتيجة رسمية.</span>'
                '<span class="en">A timed CPA practice simulator across the six sections: AUD, FAR, REG, BAR, ISC and TCP. It runs every available question in our bank for the chosen section at 1.2 minutes a question, with navigation, review flags and a question map, then a domain breakdown and a full explained review. The questions are our own, written to the syllabus, and the score is an estimate rather than an official result.</span></p>')
    body.append('<div id="mock"></div>')
    body.append(CSS)
    body.append('<script src="assets/bank-meta.js"></script>')
    body.append('<script>' + JS + '</script>')
    open(os.path.join(ROOT, 'mock.html'), 'w', encoding='utf-8').write(
        B.page('محاكي امتحان CPA بالوقت — إتقان CPA',
               'محاكي امتحان CPA تدريبي بالوقت على الأقسام الستة مع تحليل النتيجة بحسب المجالات ومراجعة كل إجابة.',
               SITE + '/mock.html', ''.join(body)))
    print('mock.html')

if __name__ == '__main__':
    gen_mock()
