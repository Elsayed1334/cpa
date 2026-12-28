# -*- coding: utf-8 -*-
# مخططات امتحان CPA الرسمية الصادرة عن AICPA — النسخة السارية من ١ يناير ٢٠٢٦.
# ثلاثة أقسام أساسية (Core): AUD / FAR / REG، وقسم تخصصي واحد (Discipline) من BAR / ISC / TCP.
# أوزان المحتوى من المخطط الرسمي: AUD 15-25/25-35/30-40/10-20 · FAR 30-40/30-40/25-35
# · REG 10-20/15-25/5-15/22-32/23-33 · BAR 40-50/35-45/10-20 · ISC 35-45/35-45/15-25
# · TCP 30-40/30-40/10-20/10-20
PARTS = [
 {'n':1,'ar':'AUD: التدقيق والتأكيد','en':'AUD: Auditing and Attestation',
  'sections':[
   {'k':'A','ar':'الأخلاقيات والمسؤوليات المهنية والمبادئ العامة','en':'Ethics, Professional Responsibilities and General Principles','pct':'15–25','topics':[
     ('a-01','الأخلاقيات والاستقلالية ومسؤوليات المدقق','Ethics, independence and the auditor’s responsibilities'),
     ('a-02','إدارة الجودة وقبول المهمة ومعايير التدقيق','Quality management, engagement acceptance and auditing standards')]},
   {'k':'B','ar':'تقييم المخاطر وبناء الاستجابة المخططة','en':'Assessing Risk and Developing a Planned Response','pct':'25–35','topics':[
     ('a-03','فهم المنشأة وبيئتها وتقييم المخاطر','Understanding the entity, its environment and assessing risk'),
     ('a-04','الرقابة الداخلية ومخاطر الرقابة','Internal control and the assessment of control risk'),
     ('a-05','الأهمية النسبية وتخطيط المهمة','Materiality and engagement planning')]},
   {'k':'C','ar':'تنفيذ الإجراءات والحصول على الأدلة','en':'Performing Further Procedures and Obtaining Evidence','pct':'30–40','topics':[
     ('a-06','إجراءات الأدلة: التأكيدات والجرد والفحص','Evidence procedures: confirmations, observation and inspection'),
     ('a-07','العينات والتحليلات وتقنية البيانات','Sampling, analytical procedures and data techniques'),
     ('a-08','التقديرات والأطراف ذات العلاقة وإجراءات الغش','Estimates, related parties and fraud procedures')]},
   {'k':'D','ar':'الوصول إلى الاستنتاجات وإعداد التقارير','en':'Forming Conclusions and Reporting','pct':'10–20','topics':[
     ('a-09','إكمال المهمة والاستمرارية والأحداث اللاحقة','Engagement completion, going concern and subsequent events'),
     ('a-10','تقارير المدقق والرأي المعدل','Audit reports and modified opinions')]},
  ]},
 {'n':2,'ar':'FAR: المحاسبة المالية والتقارير','en':'FAR: Financial Accounting and Reporting',
  'sections':[
   {'k':'A','ar':'التقارير المالية','en':'Financial Reporting','pct':'30–40','topics':[
     ('f-01','الإطار المفاهيمي والمعايير وعرض القوائم','Conceptual framework, standards and financial statement presentation'),
     ('f-02','الإيراد والعقود مع العملاء','Revenue recognition and contracts with customers')]},
   {'k':'B','ar':'حسابات مختارة من الميزانية','en':'Select Balance Sheet Accounts','pct':'30–40','topics':[
     ('f-03','النقد والمدينون والمخزون','Cash, receivables and inventory'),
     ('f-04','الأصول الثابتة والأصول غير الملموسة والاضمحلال','Property, plant and equipment, intangibles and impairment'),
     ('f-05','الالتزامات والسندات والإيجارات','Liabilities, bonds and leases'),
     ('f-06','حقوق الملكية وربحية السهم والضرائب المؤجلة','Equity, earnings per share and deferred taxes')]},
   {'k':'C','ar':'معاملات مختارة','en':'Select Transactions','pct':'25–35','topics':[
     ('f-07','اندماج الأعمال والقوائم الموحدة','Business combinations and consolidated statements'),
     ('f-08','محاسبة الحكومات المحلية والتقارير الأخرى','State and local government accounting and other reporting')]},
  ]},
 {'n':3,'ar':'REG: الضريبة والتنظيم','en':'REG: Taxation and Regulation',
  'sections':[
   {'k':'A','ar':'الأخلاقيات والمسؤوليات المهنية وإجراءات الضريبة','en':'Ethics, Professional Responsibilities and Federal Tax Procedures','pct':'10–20','topics':[
     ('r-01','أخلاقيات الممارسة الضريبية والتمثيل أمام المصلحة','Tax practice ethics and representing clients before the IRS')]},
   {'k':'B','ar':'قانون الأعمال','en':'Business Law','pct':'15–25','topics':[
     ('r-02','العقود والوكالة والمسؤولية','Contracts, agency and liability'),
     ('r-03','كيانات الأعمال والأوراق المالية والإفلاس','Business entities, securities and bankruptcy')]},
   {'k':'C','ar':'الضريبة الاتحادية لمعاملات الملكية','en':'Federal Taxation of Property Transactions','pct':'5–15','topics':[
     ('r-04','الأساس والبيع والتبادل والأرباح الرأسمالية','Basis, sales, exchanges and capital gains')]},
   {'k':'D','ar':'الضريبة الاتحادية للأفراد','en':'Federal Taxation of Individuals','pct':'22–32','topics':[
     ('r-05','دخل الفرد والاستثناءات والخصومات','Individual gross income, exclusions and deductions')]},
   {'k':'E','ar':'الضريبة الاتحادية للكيانات','en':'Federal Taxation of Entities','pct':'23–33','topics':[
     ('r-06','الشركات المساهمة والشركات الشخصية والشراكات','C corporations, S corporations and partnerships')]},
  ]},
 {'n':4,'ar':'BAR: تحليل الأعمال والتقارير','en':'BAR: Business Analysis and Reporting',
  'sections':[
   {'k':'A','ar':'تحليل الأعمال','en':'Business Analysis','pct':'40–50','topics':[
     ('b-01','تحليل القوائم المالية والمؤشرات','Financial statement analysis and performance measures'),
     ('b-02','التقييم والتنبؤ وتحليل القرار','Valuation, forecasting and decision analysis')]},
   {'k':'B','ar':'المحاسبة والتقارير الفنية','en':'Technical Accounting and Reporting','pct':'35–45','topics':[
     ('b-03','موضوعات محاسبية متقدمة','Advanced technical accounting topics')]},
   {'k':'C','ar':'الحكومات المحلية','en':'State and Local Governments','pct':'10–20','topics':[
     ('b-04','محاسبة وتقارير الحكومات المحلية','State and local government accounting and reporting')]},
  ]},
 {'n':5,'ar':'ISC: نظم المعلومات والرقابة','en':'ISC: Information Systems and Controls',
  'sections':[
   {'k':'A','ar':'نظم المعلومات وإدارة البيانات','en':'Information Systems and Data Management','pct':'35–45','topics':[
     ('i-01','حوكمة تقنية المعلومات وإدارة البيانات','IT governance and data management')]},
   {'k':'B','ar':'الأمن والسرية والخصوصية','en':'Security, Confidentiality and Privacy','pct':'35–45','topics':[
     ('i-02','الأمن السيبراني والسرية والخصوصية','Cybersecurity, confidentiality and privacy')]},
   {'k':'C','ar':'مهام تأكيد نظم المعلومات','en':'SOC Engagements and IT Controls','pct':'15–25','topics':[
     ('i-03','تقارير SOC وضوابط التغيير والتشغيل','SOC engagements and change and operations controls')]},
  ]},
 {'n':6,'ar':'TCP: الامتثال والتخطيط الضريبي','en':'TCP: Tax Compliance and Planning',
  'sections':[
   {'k':'A','ar':'امتثال وتخطيط ضريبة الفرد','en':'Individual Tax Compliance and Planning','pct':'30–40','topics':[
     ('t-01','تخطيط ضريبة الفرد والتخطيط المالي الشخصي','Individual tax planning and personal financial planning')]},
   {'k':'B','ar':'امتثال ضريبة الكيان','en':'Entity Tax Compliance','pct':'30–40','topics':[
     ('t-02','امتثال ضريبة الشركات والشراكات','Entity tax compliance for corporations and partnerships')]},
   {'k':'C','ar':'تخطيط ضريبة الكيان','en':'Entity Tax Planning','pct':'10–20','topics':[
     ('t-03','تخطيط الكيان ومعاملات الملكية','Entity planning and property transaction planning')]},
   {'k':'D','ar':'معاملات الملكية (التصرف في الأصول)','en':'Property Transactions (disposition of assets)','pct':'10–20','topics':[
     ('t-04','معاملات الملكية: التصرف في الأصول','Property transactions: disposition of assets')]},
  ]},
]

CORE = [1, 2, 3]
DISC = [4, 5, 6]
