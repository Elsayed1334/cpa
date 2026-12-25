# -*- coding: utf-8 -*-
"""بطاقات المراجعة السريعة + اختبار سريع من ١٠ أسئلة."""
import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'

def pdf_from(html_name, pdf_name):
    src_p = os.path.join(ROOT, html_name)
    out = os.path.join(ROOT, 'pdfs', pdf_name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
                    '--no-pdf-header-footer', '--print-to-pdf=' + out, 'file://' + src_p],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('pdf', pdf_name, os.path.getsize(out) if os.path.exists(out) else 'missing')


def esc(t): return html.escape(str(t), quote=False)

def ad(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

STYLE = '''<style>
.cwrap{max-width:760px;margin:16px auto 0}
.card{background:#fff;border:1.5px solid var(--line);border-radius:18px;padding:26px 24px;min-height:230px;display:flex;flex-direction:column;justify-content:center;text-align:center;cursor:pointer;transition:box-shadow .15s}
.card:hover{box-shadow:0 4px 18px rgba(11,43,66,.08)}
.card .ct{font-size:26px;font-weight:800;color:var(--navy);line-height:1.5}
.card .ce{font-size:16px;font-weight:700;color:#5b6b7b;margin-top:6px}
.card .cd{margin-top:14px;font-size:16px;line-height:1.9;color:#1f2d3a}
.card .hint{font-size:13px;color:#8b97a3;margin-top:12px}
.cbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;justify-content:center;margin:14px 0}
.cbar .chip{cursor:pointer}
.cbar .chip.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.cstat{text-align:center;color:#5b6b7b;font-size:14px;margin-top:6px}
.qbox{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:18px 20px;margin:14px 0}
.qstem{font-size:17px;font-weight:700;line-height:1.8;color:var(--navy);margin-bottom:12px}
.qopt{display:block;width:100%;text-align:right;background:#f7fafb;border:1.5px solid var(--line);border-radius:12px;padding:11px 14px;margin:8px 0;font-size:15.5px;font-family:inherit;cursor:pointer;line-height:1.7}
html[lang=en] .qopt{text-align:left}
.qopt:hover{border-color:var(--teal)}
.qopt.right{background:#e7f6f1;border-color:#0b6b4f;font-weight:700}
.qopt.wrong{background:#fdecea;border-color:#b42318}
.qopt:disabled{cursor:default}
.qexp{background:#f0f8f6;border:1px solid #14b8a633;border-radius:12px;padding:10px 14px;margin-top:10px;font-size:15px;line-height:1.85}
.qwhy{margin:6px 0 0;font-size:14px;color:#41525f}
.qmeta{display:flex;justify-content:space-between;gap:10px;font-size:13.5px;color:#7a8794;margin-bottom:4px}
</style>'''

def gen_cards():
    g = json.load(open(os.path.join(ROOT, 'data', 'glossary.json'), encoding='utf-8'))
    terms = [{'a': t['a'], 'e': t['e'], 'da': t['da'], 'de': t['de'], 'c': t['c']} for t in g['terms']]
    cats = [{'k': 'all', 'ar': 'الكل', 'en': 'All'}] + [{'k': c['k'], 'ar': c['ar'], 'en': c['en']} for c in g['cats']]
    body = []
    body.append(STYLE)
    body.append('<h1><span class="ar">بطاقات المراجعة والاختبار السريع</span><span class="en">Flashcards and quick quiz</span></h1>')
    body.append('<p class="sub"><span class="ar">بطاقات للمصطلحات تُقلب بالنقر، واختبار من عشرة أسئلة بإجابة مشروحة بعد كل سؤال. كل شيء يعمل في متصفحك بلا حساب.</span>'
                '<span class="en">Term cards that flip on click, plus a ten-question quiz with an explanation after each answer. Everything runs in your browser with no account.</span></p>')

    # flashcards
    body.append('<section class="sec"><h2><span class="ar">بطاقات المصطلحات</span><span class="en">Term flashcards</span></h2>')
    body.append('<div class="cwrap"><div class="cbar" id="cfilter">' + ''.join(
        '<button class="chip cchip%s" type="button" data-k="%s"><span class="ar">%s</span><span class="en">%s</span></button>'
        % (' on' if i == 0 else '', c['k'], esc(c['ar']), esc(c['en'])) for i, c in enumerate(cats)) + '</div>')
    body.append('<div class="card" id="fcard" role="button" tabindex="0" aria-label="flashcard">'
                '<div class="ct" id="fct">—</div><div class="ce" id="fce"></div>'
                '<div class="cd" id="fcd" style="display:none"></div>'
                '<div class="hint"><span class="ar">انقر لإظهار التعريف</span><span class="en">Click to reveal the definition</span></div></div>')
    body.append('<div class="cbar"><button class="chip" id="fprev" type="button"><span class="ar">السابق</span><span class="en">Previous</span></button>'
                '<button class="chip" id="fnext" type="button"><span class="ar">التالي</span><span class="en">Next</span></button>'
                '<button class="chip" id="fshuf" type="button"><span class="ar">خلط</span><span class="en">Shuffle</span></button>'
                '<button class="chip" id="fknow" type="button"><span class="ar">أعرفها ✓</span><span class="en">I know it ✓</span></button></div>')
    body.append('<div class="cstat" id="fstat"></div></div></section>')

    # quick quiz
    body.append('<section class="sec"><h2><span class="ar">اختبار سريع — ١٠ أسئلة</span><span class="en">Quick quiz — 10 questions</span></h2>')
    body.append('<div class="note"><span class="ar">كل سؤال يعرض الإجابة الصحيحة وسبب كل اختيار فور اختيارك، وتُحفظ النتيجة في صفحة <a href="progress.html">تقدمي</a>.</span>'
                '<span class="en">Each question shows the correct answer and why every option is right or wrong as soon as you choose, and the result feeds <a href="progress.html">My progress</a>.</span></div>')
    body.append('<div class="cbar" id="qparts"><button class="chip qp on" type="button" data-p="0"><span class="ar">من كل الأقسام</span><span class="en">All sections</span></button>'
                '<button class="chip qp" type="button" data-p="1"><span class="ar">AUD</span><span class="en">AUD</span></button>'
                '<button class="chip qp" type="button" data-p="2"><span class="ar">FAR</span><span class="en">FAR</span></button>'
                '<button class="chip qp" type="button" data-p="3"><span class="ar">REG</span><span class="en">REG</span></button>'
                '<button class="chip qp" type="button" data-p="4"><span class="ar">BAR</span><span class="en">BAR</span></button>'
                '<button class="chip qp" type="button" data-p="5"><span class="ar">ISC</span><span class="en">ISC</span></button>'
                '<button class="chip qp" type="button" data-p="6"><span class="ar">TCP</span><span class="en">TCP</span></button>'
                '</div>')
    body.append('<div id="qroot"><p><button class="chip" id="qstart" type="button"><span class="ar">ابدأ ١٠ أسئلة</span><span class="en">Start 10 questions</span></button></p></div></section>')

    body.append('<script>window.CPA_TERMS=' + json.dumps(terms, ensure_ascii=False) + ';</script>')
    body.append(JS)
    out = B.page('بطاقات المراجعة والاختبار السريع — إتقان CPA',
                 'بطاقات مصطلحات CPA عربي/إنجليزي واختبار سريع من عشرة أسئلة بإجابات مشروحة، يعمل في المتصفح بلا حساب.',
                 SITE + '/cards.html', ''.join(body))
    p = os.path.join(ROOT, 'cards.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('cards.html', os.path.getsize(p))
    pdf_from('cards.html', 'cards.pdf')

JS = r'''
<script>
(function(){
  var TERMS=window.CPA_TERMS||[];
  var KNOWN='cpa-cards';
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function txt(x){ if(x==null) return ''; if(typeof x==='string') return x; var l=document.documentElement.lang||'ar'; return x[l]||x.ar||x.en||''; }
  function load(k,d){try{var v=JSON.parse(localStorage.getItem(k)||'null');return v===null?d:v}catch(e){return d}}
  var known=load(KNOWN,{});

  /* ---------- flashcards ---------- */
  var order=[], idx=0, cat='all', flip=false;
  function buildOrder(){
    order=TERMS.map(function(t,i){return i;}).filter(function(i){return cat==='all'||TERMS[i].c===cat;});
  }
  function renderCard(){
    var el=document.getElementById('fcard');
    if(!order.length){ document.getElementById('fct').textContent='—'; document.getElementById('fce').textContent=''; document.getElementById('fcd').style.display='none'; document.getElementById('fstat').textContent=''; return; }
    var t=TERMS[order[idx]];
    document.getElementById('fct').textContent=t.a;
    document.getElementById('fce').textContent=t.e;
    var cd=document.getElementById('fcd');
    cd.textContent=(document.documentElement.lang==='en'? t.de : t.da);
    cd.style.display=flip?'block':'none';
    var kn=Object.keys(known).filter(function(k){return known[k];}).length;
    document.getElementById('fstat').innerHTML='<span dir="ltr" style="unicode-bidi:isolate">'+(idx+1)+' / '+order.length+'</span> · <span class="ar">تعرف '+kn+' من '+TERMS.length+'</span><span class="en">know '+kn+' of '+TERMS.length+'</span>';
    document.getElementById('fknow').className='chip'+(known[t.a]?' on':'');
  }
  buildOrder(); renderCard();
  document.getElementById('fcard').onclick=function(){ flip=!flip; renderCard(); };
  document.getElementById('fcard').onkeydown=function(e){ if(e.key===' '||e.key==='Enter'){ flip=!flip; renderCard(); } };
  document.getElementById('fnext').onclick=function(){ if(!order.length)return; idx=(idx+1)%order.length; flip=false; renderCard(); };
  document.getElementById('fprev').onclick=function(){ if(!order.length)return; idx=(idx-1+order.length)%order.length; flip=false; renderCard(); };
  document.getElementById('fshuf').onclick=function(){ for(var i=order.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=order[i];order[i]=order[j];order[j]=x;} idx=0; flip=false; renderCard(); };
  document.getElementById('fknow').onclick=function(){ if(!order.length)return; var t=TERMS[order[idx]]; known[t.a]=!known[t.a]; try{localStorage.setItem(KNOWN,JSON.stringify(known))}catch(e){} renderCard(); };
  [].slice.call(document.querySelectorAll('.cchip')).forEach(function(c){ c.onclick=function(){
    [].slice.call(document.querySelectorAll('.cchip')).forEach(function(x){x.classList.remove('on');});
    c.classList.add('on'); cat=c.getAttribute('data-k'); idx=0; flip=false; buildOrder(); renderCard(); }; });

  /* ---------- quick quiz ---------- */
  var part=0, qs=[], qi=0, score=0, answered=false;
  function loadBank(p, cb){
    if(window['BANK_P'+p]) return cb(window['BANK_P'+p]);
    var s=document.createElement('script'); s.src='assets/bank-p'+p+'.js';
    s.onload=function(){ cb(window['BANK_P'+p]||[]); }; s.onerror=function(){ cb([]); };
    document.head.appendChild(s);
  }
  function pick(){
    var want=10, out=[];
    function take(arr){ arr.forEach(function(q){ out.push(q); }); }
    if(part===0){
      var parts=[1,2,3,4,5,6], got=0, need=want, done=0;
      parts.forEach(function(p){
        loadBank(p,function(list){
          var k=Math.min(Math.ceil(want/parts.length), list.length);
          var sh=list.slice(); for(var i=sh.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=sh[i];sh[i]=sh[j];sh[j]=x;}
          take(sh.slice(0,k));
          done++;
          if(done===parts.length){ qs=out.slice(0,want); startQuiz(); }
        });
      });
    } else {
      loadBank(part,function(list){
        var sh=list.slice(); for(var i=sh.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=sh[i];sh[i]=sh[j];sh[j]=x;}
        qs=sh.slice(0,want); startQuiz();
      });
    }
  }
  function startQuiz(){
    qi=0; score=0; answered=false;
    if(!qs.length){ document.getElementById('qroot').innerHTML='<div class="note">لا توجد أسئلة محمّلة.</div>'; return; }
    renderQ();
  }
  function renderQ(){
    var q=qs[qi], root=document.getElementById('qroot');
    var opts=q.o.map(function(o,j){
      return '<button class="qopt" type="button" data-j="'+j+'">'+'ABCD'.charAt(j)+') '+esc(txt(o))+'</button>';
    }).join('');
    root.innerHTML='<div class="qbox"><div class="qmeta"><span><span class="ar">سؤال</span><span class="en">Question</span> <span dir="ltr">'+(qi+1)+' / '+qs.length+'</span></span>'+
      '<span><span class="ar">الجزء</span><span class="en">Part</span> '+q.p+'</span></div>'+
      '<div class="qstem">'+esc(txt(q.q))+'</div>'+opts+'<div id="qfb"></div></div>';
    [].slice.call(root.querySelectorAll('.qopt')).forEach(function(b){ b.onclick=function(){ answer(+b.getAttribute('data-j')); }; });
  }
  function answer(j){
    if(answered) return; answered=true;
    var q=qs[qi], ok=(j===q.a); if(ok) score++;
    var btns=[].slice.call(document.querySelectorAll('.qopt'));
    btns.forEach(function(b,k){ b.disabled=true; if(k===q.a) b.classList.add('right'); else if(k===j) b.classList.add('wrong'); });
    var why=q.x.map(function(x,k){ if(!x) return ''; var s=txt(x); if(!s) return ''; return '<div class="qwhy">'+'ABCD'.charAt(k)+') '+esc(s)+'</div>'; }).join('');
    document.getElementById('qfb').innerHTML='<div class="qexp"><b>'+(ok?'✔ ':'✘ ')+'<span class="ar">الإجابة الصحيحة</span><span class="en">Correct answer</span>: '+'ABCD'.charAt(q.a)+'</b>'+
      '<div style="margin-top:6px">'+esc(txt(q.w))+'</div>'+why+'</div>'+
      '<p style="margin:12px 0 0"><button class="chip on" id="qnext" type="button">'+(qi+1<qs.length?'<span class="ar">السؤال التالي</span><span class="en">Next question</span>':'<span class="ar">النتيجة</span><span class="en">See result</span>')+'</button></p>';
    document.getElementById('qnext').onclick=function(){ if(qi+1<qs.length){ qi++; answered=false; renderQ(); } else { finish(); } };
    // record into per-topic history used by the progress page
    try{
      var h=load('cpa-qhist',{});
      var id=q.s+'#'+String(txt(q.q)).slice(0,24);
      h[id]=h[id]||{c:0,n:0}; h[id].n++; if(ok) h[id].c++;
      localStorage.setItem('cpa-qhist',JSON.stringify(h));
    }catch(e){}
  }
  function finish(){
    var pct=Math.round(score/qs.length*100);
    document.getElementById('qroot').innerHTML='<div class="qbox"><h3><span class="ar">النتيجة</span><span class="en">Result</span></h3>'+
      '<div class="calc"><div class="cl"><span><span class="ar">الصحيح</span><span class="en">Correct</span></span><b><span dir="ltr">'+score+' / '+qs.length+'</span></b></div>'+
      '<div class="cl"><span>%</span><b><span dir="ltr">'+pct+'%</span></b></div></div>'+
      '<p><button class="chip on" id="qagain" type="button"><span class="ar">عشرة أسئلة أخرى</span><span class="en">Another ten</span></button> '+
      '<a class="chip" href="progress.html"><span class="ar">تقدمي</span><span class="en">My progress</span></a> '+
      '<a class="chip" href="mock.html"><span class="ar">المحاكي الكامل</span><span class="en">Full mock exam</span></a></p></div>';
    document.getElementById('qagain').onclick=function(){ pick(); };
  }
  [].slice.call(document.querySelectorAll('.qp')).forEach(function(b){ b.onclick=function(){
    [].slice.call(document.querySelectorAll('.qp')).forEach(function(x){x.classList.remove('on');});
    b.classList.add('on'); part=+b.getAttribute('data-p'); }; });
  document.getElementById('qstart').onclick=function(){ pick(); };
})();
</script>'''

if __name__ == '__main__':
    gen_cards()
