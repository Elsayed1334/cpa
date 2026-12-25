import json, os
ROOT='/downloads/cpa/data/qbank'
NEW={'a-09':[
 {"p":1,"s":"a-09",
  "d":{"ar":"إكمال المهمة والاستمرارية والأحداث اللاحقة","en":"Engagement completion, going concern and subsequent events"},
  "q":{"ar":"ما الفترة التي يجب أن يفحص فيها المدقق الأحداث اللاحقة؟",
        "en":"Over what period should the auditor review subsequent events?"},
  "o":[{"ar":"يوم إصدار التقرير فقط","en":"The report date only"},
       {"ar":"من تاريخ القوائم حتى تاريخ التقرير","en":"From the statement date to the report date"},
       {"ar":"سنة كاملة بعد التقرير","en":"A full year after the report"},
       {"ar":"لا فترة محددة","en":"No defined period"}],
  "a":1,
  "w":{"ar":"المسؤولية تغطي الفترة بين تاريخ القوائم وتاريخ التقرير، لأن التقرير يشهد على الحالة عند تاريخه.",
        "en":"Responsibility covers the period between the statement date and the report date, because the report speaks to the position at its date."},
  "x":[{"ar":"تاريخ التقرير نهاية الفترة لا كلها.","en":"The report date ends the period, it is not the whole of it."},
       {"ar":"سنة كاملة تتجاوز المسؤولية.","en":"A full year exceeds the duty."},
       {"ar":"الفترة محددة.","en":"The period is defined."},
       {"ar":"","en":""}],
  "lv":2,"df":"medium","src":"qbank"},
 {"p":1,"s":"a-09",
  "d":{"ar":"إكمال المهمة والاستمرارية والأحداث اللاحقة","en":"Engagement completion, going concern and subsequent events"},
  "q":{"ar":"ما الإجراء الأنسب عند وقوع حدث لاحق جوهري يستدعي تعديل القوائم ورفضت الإدارة التعديل؟",
        "en":"What is the right step where a material subsequent event requires adjustment and management refuses?"},
  "o":[{"ar":"إصدار رأي غير معدل","en":"Issue an unmodified opinion"},
       {"ar":"تعديل الاستنتاج وإبلاغ الحوكمة","en":"Modify the conclusion and report to governance"},
       {"ar":"تأجيل الإصدار سنة","en":"Delay issuance for a year"},
       {"ar":"إخفاء الحدث","en":"Conceal the event"}],
  "a":1,
  "w":{"ar":"الحدث الجوهري غير المعالج يجعل القوائم مضللة، فيُعدَّل الاستنتاج ويُبلَّغ للحوكمة.",
        "en":"An unaddressed material event makes the statements misleading, so the conclusion is modified and governance informed."},
  "x":[{"ar":"الرأي غير المعدل يخالف المسؤولية.","en":"An unmodified opinion breaches duty."},
       {"ar":"التأجيل الطويل تعطيل.","en":"A long delay is obstruction."},
       {"ar":"الإخفاء انتهاك.","en":"Concealment is a breach."},
       {"ar":"","en":""}],
  "lv":2,"df":"medium","src":"qbank"},
]}
for slug,qs in NEW.items():
    p=os.path.join(ROOT,slug+'.json')
    d=json.load(open(p,encoding='utf-8'))
    have={q['q']['en'] for q in d['questions']}
    added=0
    for q in qs:
        if q['q']['en'] in have: continue
        d['questions'].append(q); added+=1
    json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(slug,'added',added,'total',len(d['questions'])+8)
