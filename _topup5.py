import json
p='/downloads/cpa/data/qbank/f-05.json'
d=json.load(open(p,encoding='utf-8'))
extra={"p":2,"s":"f-05",
 "d":{"ar":"الالتزامات والسندات والإيجارات","en":"Liabilities, bonds and leases"},
 "q":{"ar":"ما الأثر على الالتزام عند دفع قسط تأمين مقدم لمدة سنة؟",
       "en":"What is the effect of prepaying a one-year insurance premium?"},
 "o":[{"ar":"زيادة الالتزامات","en":"Liabilities increase"},
      {"ar":"أصل مؤجل يُستهلك شهريًا، ولا التزام","en":"A prepaid asset amortized monthly, with no liability"},
      {"ar":"مصروف فوري","en":"Immediate expense"},
      {"ar":"إيراد مؤجل","en":"Deferred revenue"}],
 "a":1,
 "w":{"ar":"الدفع المقدم يمنح المنشأة منفعة مستقبلية، فهو أصل لا التزام، ويُستهلك على مدة التغطية.",
       "en":"A prepayment gives the entity future benefit, so it is an asset rather than a liability, consumed over the coverage period."},
 "x":[{"ar":"لا التزام على المنشأة.","en":"There is no obligation."},
      {"ar":"الصرف الفوري يخالف المقابلة.","en":"Immediate expensing breaks matching."},
      {"ar":"الإيراد المؤجل يخص البائع.","en":"Deferred revenue belongs to the seller."},
      {"ar":"","en":""}],
 "lv":1,"df":"easy","src":"qbank"}
if extra['q']['en'] not in {q['q']['en'] for q in d['questions']}:
    d['questions'].append(extra)
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('f-05 total',len(d['questions'])+8)
