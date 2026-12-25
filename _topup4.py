import json
p='/downloads/cpa/data/qbank/a-10.json'
d=json.load(open(p,encoding='utf-8'))
extra={"p":1,"s":"a-10",
 "d":{"ar":"تقارير المدقق والرأي المعدل","en":"Audit reports and modified opinions"},
 "q":{"ar":"أي مما يلي يقلل فائدة التقرير للقارئ الخارجي؟",
       "en":"Which reduces a report’s usefulness to an external reader?"},
 "o":[{"ar":"ترتيب منطقي من الهدف إلى الاستنتاج","en":"A logical order from objective to conclusion"},
      {"ar":"استخدام مصطلحات فنية غير معرّفة","en":"Using technical terms without definition"},
      {"ar":"ذكر الأساس المعياري","en":"Stating the criteria"},
      {"ar":"إبراز الملاحظات الجوهرية","en":"Highlighting material findings"}],
 "a":1,
 "w":{"ar":"المصطلح غير المعرّف يجعل التقرير غير مفهوم لمن لا يعرف لغة التخصص، فيفقد التقرير وظيفته في الإبلاغ.",
       "en":"Undefined jargon leaves the report unintelligible to non-specialists, defeating its reporting purpose."},
 "x":[{"ar":"الترتيب المنطقي يساعد.","en":"Logical order helps."},
      {"ar":"المعيار يوضح الأساس.","en":"Criteria clarify the basis."},
      {"ar":"الإبراز يوجه الانتباه.","en":"Highlighting guides attention."},
      {"ar":"","en":""}],
 "lv":1,"df":"easy","src":"qbank"}
if extra['q']['en'] not in {q['q']['en'] for q in d['questions']}:
    d['questions'].append(extra)
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('a-10 total',len(d['questions'])+8)
