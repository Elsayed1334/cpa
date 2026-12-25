import json, os

ROOT = '/downloads/cpa/data/qbank'

NEW = {
 'a-04': [
  {"p": 1, "s": "a-04",
   "d": {"ar": "الرقابة الداخلية ومخاطر الرقابة", "en": "Internal control and the assessment of control risk"},
   "q": {"ar": "ما المقصود بـ«نقطة الرقابة الحرجة» (key control)؟",
         "en": "What is a key control?"},
   "o": [{"ar": "أي ضابط مكتوب في الإجراءات", "en": "Any control written in the procedures"},
         {"ar": "ضابط يعالج خطرًا جوهريًا ولا يوجد ضابط آخر يعوّضه بفاعلية", "en": "A control addressing a significant risk with no other effective compensating control"},
         {"ar": "الضابط الذي ينفذه المدير فقط", "en": "A control performed only by the manager"},
         {"ar": "الضابط المؤتمت فقط", "en": "An automated control only"}],
   "a": 1,
   "w": {"ar": "الضابط الحرجة تُحدد بأثرها على خطر جوهري وبغياب بديل يعوّضها، فتصبح محور الاختبار وليس مجرد بند في الإجراءات.",
         "en": "Key controls are identified by their effect on a significant risk and the absence of an effective substitute, which makes them the focus of testing."},
   "x": [{"ar": "كل ضابط مكتوب ليس حرجًا.", "en": "Not every documented control is key."},
         {"ar": "من ينفذه ليس معيارًا.", "en": "The performer is not the criterion."},
         {"ar": "الآلي ليس شرطًا.", "en": "Automation is not required."},
         {"ar": "", "en": ""}],
   "lv": 2, "df": "medium", "src": "qbank"},
 ],
 'a-06': [
  {"p": 1, "s": "a-06",
   "d": {"ar": "إجراءات الأدلة: التأكيدات والجرد والفحص", "en": "Evidence procedures: confirmations, observation and inspection"},
   "q": {"ar": "أي مما يلي يزيد خطر أن يكون الجرد المادي غير دقيق؟",
         "en": "Which increases the risk that a physical count is inaccurate?"},
   "o": [{"ar": "تعليمات عدّ مكتوبة مسبقًا", "en": "Written count instructions issued in advance"},
         {"ar": "حركة أصناف مستمرة أثناء العدّ بلا ضابط قطع", "en": "Continuous movement of items during the count with no cut-off control"},
         {"ar": "فريق عدّ مدرب", "en": "A trained counting team"},
         {"ar": "عدّ مزدوج لعينة", "en": "Double counting of a sample"}],
   "a": 1,
   "w": {"ar": "بلا ضابط قطع، قد تُحسب الأصناف مرتين أو تُغفل، فيصبح رقم الجرد غير موثوق بغض النظر عن دقة الفريق.",
         "en": "Without a cut-off control, items may be counted twice or missed, making the count unreliable regardless of team accuracy."},
   "x": [{"ar": "التعليمات تقلل الخطر.", "en": "Instructions reduce risk."},
         {"ar": "التدريب يقلل الخطر.", "en": "Training reduces risk."},
         {"ar": "العدّ المزدوج يقلل الخطر.", "en": "Double counting reduces risk."},
         {"ar": "", "en": ""}],
   "lv": 2, "df": "medium", "src": "qbank"},
  {"p": 1, "s": "a-06",
   "d": {"ar": "إجراءات الأدلة: التأكيدات والجرد والفحص", "en": "Evidence procedures: confirmations, observation and inspection"},
   "q": {"ar": "أفضل تفسير لكون الدليل من داخل المنشأة أضعف من دليل خارجي هو:",
         "en": "The best reason internal evidence is weaker than external evidence is:"},
   "o": [{"ar": "لأنه أرخص", "en": "It is cheaper"},
         {"ar": "لأن من أعدّه قد يكون له مصلحة في النتيجة", "en": "Its preparer may have an interest in the outcome"},
         {"ar": "لأنه إلكتروني", "en": "It is electronic"},
         {"ar": "لأنه غير مكتوب", "en": "It is unwritten"}],
   "a": 1,
   "w": {"ar": "الموثوقية تُقاس بمدى استقلال المصدر عن الموضوع، لا بالتكلفة أو الشكل. المصدر الداخلي قد يكون متحيّزًا بغير قصد.",
         "en": "Reliability follows the source’s independence from the subject matter, not cost or form. An internal source may be unintentionally biased."},
   "x": [{"ar": "التكلفة ليست معيار موثوقية.", "en": "Cost is not a reliability criterion."},
         {"ar": "الشكل الإلكتروني ليس السبب.", "en": "Electronic form is not the reason."},
         {"ar": "عدم الكتابة يخص نوعًا واحدًا.", "en": "Being unwritten applies only to one type."},
         {"ar": "", "en": ""}],
   "lv": 2, "df": "medium", "src": "qbank"},
 ],
}

for slug, qs in NEW.items():
    path = os.path.join(ROOT, slug + '.json')
    d = json.load(open(path, encoding='utf-8'))
    have = {q['q']['en'] for q in d['questions']}
    added = 0
    for q in qs:
        if q['q']['en'] in have:
            continue
        d['questions'].append(q)
        added += 1
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, 'added', added, 'total with topic questions', len(d['questions']) + 8)
