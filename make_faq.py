# -*- coding: utf-8 -*-
"""صفحة الأسئلة الشائعة عن امتحان CPA + بيانات منظمة FAQPage."""
import os, sys, json, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cpa.itqan-ifrs.com'


def esc(t):
    return html.escape(str(t), quote=False)


def pdf_from(html_name, pdf_name):
    src = os.path.join(ROOT, html_name)
    out = os.path.join(ROOT, 'pdfs', pdf_name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
                    '--no-pdf-header-footer', '--print-to-pdf=' + out, 'file://' + src],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('pdf', pdf_name, os.path.getsize(out) if os.path.exists(out) else 'missing')


Q = [
 ("ما امتحان CPA؟",
  "What is the CPA Exam?",
  "الامتحان الموحد للمحاسب العام المعتمد (Uniform CPA Examination) امتحان من أربعة أقسام، مجموع وقت الاختبار فيه ١٦ ساعة، ويشترط في كل الولايات القضائية للحصول على ترخيص CPA. تملكه AICPA، ويُقدَّم في مراكز Prometric نيابة عن مجالس المحاسبة في الولايات. تحققنا من ذلك على مواقع AICPA وNASBA في ٢٥ ديسمبر ٢٠٢٦.",
  "The Uniform CPA Examination is a four-section exam with 16 hours of total testing time, required in every jurisdiction for CPA licensure. It is owned by the AICPA and administered at Prometric test centres on behalf of the state boards of accountancy. Verified on the AICPA and NASBA sites on 25 December 2026."),
 ("ما أقسام الامتحان؟",
  "What are the exam sections?",
  "ثلاثة أقسام أساسية: AUD التدقيق والتأكيد، وFAR المحاسبة المالية والتقارير، وREG الضريبة والتنظيم. وقسم رابع تختاره من ثلاثة أقسام تخصص: BAR تحليل الأعمال والتقارير، أو ISC نظم المعلومات والرقابة، أو TCP الامتثال والتخطيط الضريبي. كل قسم مدته أربع ساعات.",
  "Three Core sections: AUD Auditing and Attestation, FAR Financial Accounting and Reporting, and REG Regulation. Plus one Discipline section of your choice from BAR Business Analysis and Reporting, ISC Information Systems and Controls, or TCP Tax Compliance and Planning. Each section is four hours."),
 ("ما معنى قسم التخصص وكيف أختاره؟",
  "What is the Discipline section and how do I choose it?",
  "الأقسام الأساسية الثلاثة إلزامية، والرابع تخصص تختاره مرة واحدة بحسب مسارك المهني: BAR لمن يعمل في التقارير والتحليل والتقييم، وISC لمن يعمل في نظم المعلومات والرقابة والأمن، وTCP لمن يعمل في الضريبة والتخطيط. القرار استراتيجي لأن كل قسم تخصص له محتوى مختلف، فراجع وصف الأقسام في موقعنا قبل الاختيار.",
  "The three Core sections are mandatory, while the fourth is a Discipline you choose once, based on your career path: BAR for reporting, analysis and valuation; ISC for information systems, controls and security; TCP for tax and planning. The choice is strategic because each Discipline has different content, so review the section pages on this site before deciding."),
 ("كم درجة النجاح؟",
  "What is the passing score?",
  "النجاح في أي قسم يتطلب ٧٥ أو أعلى. درجات الأقسام لا تُجمع، وكل قسم يُقيَّم منفصلًا، وتقرير الأداء يوضح المجالات التي تحتاج تحسينًا. المصدر: AICPA وNASBA، تحققنا منه في ٢٥ ديسمبر ٢٠٢٦.",
  "Passing any section requires a score of 75 or higher. Section scores are not combined, each section is assessed separately, and the performance report shows the areas needing improvement. Source: AICPA and NASBA, verified on 25 December 2026."),
 ("مما يتكون كل قسم؟",
  "What is each section made of?",
  "كل قسم خمس مجموعات (testlets): أول مجموعتين أسئلة اختيار من متعدد، والثلاث التالية مهام محاكاة قائمة على سيناريوهات (task-based simulations). تتنقل داخل المجموعة بحرية، وبعد تسليمها لا يمكنك الرجوع إليها.",
  "Each section has five testlets: the first two are multiple-choice questions, and the next three are scenario-based task-based simulations. You can move freely within a testlet, but once submitted you cannot return to it."),
 ("هل الاختبار متاح طول السنة؟",
  "Is the exam available all year?",
  "نعم، الاختبار مستمر طول السنة. توفر المواعيد تحدده مراكز Prometric كل على حدة، ويُنصح بالحجز مبكرًا. بعد استلام إشعار الجدولة (NTS) يمكنك الحجز، والحد الأدنى خمسة أيام قبل الموعد مع توصية بالحجز قبل ٤٥ يومًا. المصدر: NASBA.",
  "Yes, testing is continuous throughout the year. Appointment availability is set by each Prometric centre independently and early booking is advised. Once you receive your Notice to Schedule (NTS) you can book, with a minimum of five days ahead and a recommendation to book 45 days ahead. Source: NASBA."),
 ("هل يوجد وقت راحة داخل القسم؟",
  "Is there a break during a section?",
  "نعم، تُعرض استراحة موحدة ١٥ دقيقة في منتصف كل قسم تقريبًا، ويمكن قبولها أو رفضها، ولا تُحسب من وقت الاختبار. وهناك استراحات اختيارية بين المجموعات تُحسب من الوقت.",
  "Yes. A standardised 15-minute break is offered roughly midway through each section, may be accepted or declined, and does not count against testing time. Optional breaks between testlets do count."),
 ("بأي لغة يُقدَّم الامتحان؟",
  "In what language is the exam given?",
  "بالإنجليزية فقط. المحتوى في موقعنا عربي وإنجليزي على نفس الصفحة، والمصطلحات الإنجليزية مكتوبة كما تظهر في الامتحان لتتعوّد عليها.",
  "In English only. Our content is Arabic and English on the same page, with English terms written as they appear in the exam so you get used to them."),
 ("ما شروط الأهلية للتقدم للامتحان؟",
  "What are the eligibility requirements?",
  "تحددها مجالس المحاسبة في ٥٥ ولاية قضائية، وتختلف في الساعات الدراسية والمقررات المطلوبة والخبرة. لا يوجد شرط موحّد، فراجع مجلس الولاية التي ستتقدم فيها قبل أي دفع.",
  "They are set by the boards of accountancy in 55 jurisdictions and differ in required credit hours, courses and experience. There is no single requirement, so check the board of the jurisdiction you apply to before paying anything."),
 ("ما مدة صلاحية الأقسام التي أنجح فيها؟",
  "How long do passed sections stay valid?",
  "المدة تحددها الولاية القضائية، وتختلف بين مجالس المحاسبة، وقد تغيّرت في السنوات الأخيرة. راجع NASBA أو مجلس ولايتك للمدة السارية عليك، ولا تعتمد على رقم منقول من مصدر غير رسمي.",
  "The period is set by the jurisdiction and differs between boards, and it has changed in recent years. Check NASBA or your state board for the period that applies to you rather than relying on a figure from an unofficial source."),
 ("كم رسوم الامتحان؟",
  "How much does the exam cost?",
  "الرسوم تتكون من رسوم طلب ورسوم إدارة ورسوم لكل قسم، وتختلف بحسب الولاية، وتُضاف رسوم لمن يختبر في غوام أو في مراكز دولية. المرجع النهائي هو مواد الطلب في ولايتك، وليست أي أرقام منشورة على مواقع غير رسمية.",
  "Fees comprise an application fee, an administration fee and a fee per section, and vary by jurisdiction, with additional charges for testing in Guam or at international centres. Your jurisdiction’s application materials are the final authority, not figures published on unofficial sites."),
 ("كيف أجدول موعد الاختبار؟",
  "How do I schedule the exam?",
  "أولًا تُقدّم الطلب إلى مجلس الولاية، وبعد الموافقة تستلم إشعار الجدولة (NTS)، ثم تحجز في Prometric. لا يمكن الحجز قبل استلام الإشعار، وكل قسم يحتاج إشعارًا مستقلًا.",
  "First you apply to the state board, then on approval you receive a Notice to Schedule (NTS), then you book with Prometric. You cannot book before the notice, and each section needs its own notice."),
 ("هل الموقع مجاني؟",
  "Is the site free?",
  "نعم. كل المحتوى مجاني: الشرح، والحالات العملية، وبنك الأسئلة، والمحاكي، والقاموس، والبطاقات، وملفات PDF. لا حساب، ولا دفع، ولا إعلانات، ولا جمع بيانات.",
  "Yes. All content is free: explanations, practice cases, the question bank, the simulator, the glossary, the flashcards and the PDFs. No account, no payment, no ads and no data collection."),
 ("هل المحتوى منقول من AICPA أو من كورسات تجارية؟",
  "Is the content copied from the AICPA or commercial courses?",
  "لا. المحتوى من تأليفنا ومبني على مخططات الامتحان الرسمية المعلنة (Blueprints) وعلى المعايير المنشورة، ولا ننسخ مواد AICPA أو Becker أو Wiley أو Gleim أو غيرها ولا نعيد نشرها. وحيث نذكر رقمًا رسميًا نشير إلى مصدره وتاريخ التحقق.",
  "No. The content is written by us from the published exam blueprints and public standards. We do not copy or republish material from the AICPA, Becker, Wiley, Gleim or others, and where an official figure appears we cite the source and the date verified."),
 ("هل يغني الموقع عن كورس تحضيري؟",
  "Does the site replace a review course?",
  "الموقع يشرح المفاهيم ويعطيك تدريبًا وأسئلة مشروحة وتتبّعًا للتقدم، لكنه لا يبيع وعودًا. الكورسات التجارية تقدّم عادةً بنك أسئلة أكبر وتخطيطًا زمنيًا وإحصاءات أداء أعمق. استخدم الموقع أساسًا للفهم والمراجعة، وقرّر بحسب وقتك وميزانيتك.",
  "The site explains concepts and gives you practice, explained questions and progress tracking, but it does not sell promises. Commercial courses usually offer a larger question bank, a schedule and deeper performance statistics. Use the site as a foundation for understanding and revision, and decide based on your time and budget."),
 ("كيف أبدأ الدراسة على الموقع؟",
  "How do I start studying on the site?",
  "ابدأ من صفحة القسم الذي تدرسّه، واقرأ كل موضوع بالترتيب: الشجرة، ثم الفكرة ببساطة، ثم التفاصيل، ثم التطبيق المهني، ثم الحالة العملية بالأرقام، ثم نقاط الحفظ والأخطاء، ثم الأسئلة والملخص. علّم الموضوع كمقروء، ثم اختبر نفسك في بنك الأسئلة ثم في المحاكي، وتابع النتيجة في صفحة التقدم.",
  "Start from the section page you are studying and read each topic in order: the tree, the simple idea, the detail, the professional application, the numeric practice case, the memory points and common mistakes, then the questions and the summary. Mark the topic as read, test yourself in the question bank then the simulator, and track results on the progress page."),
 ("هل الشرح عربي أم إنجليزي؟",
  "Is the content in Arabic or English?",
  "الاثنان على نفس الصفحة: عربي للفهم، وإنجليزي للمصطلح كما يظهر في الامتحان. زر اللغة في الأعلى يبدّل عرض الصفحة، والملفات PDF تحتوي النسختين.",
  "Both on the same page: Arabic for understanding and English for the term as it appears in the exam. The language button at the top switches the page display, and the PDFs contain both versions."),
 ("كيف أتابع تقدمي؟",
  "How do I track my progress?",
  "صفحة «تقدمي» تجمع المواضيع التي علّمتها كمقروءة، ونتائج المحاكي، وأضعف المجالات. كل ذلك محفوظ في متصفحك فقط، ولا يُرسل إلى أي مكان، ويمكنك مسحه في أي وقت.",
  "The progress page brings together the topics you marked as read, your simulator results and your weakest areas. Everything is stored only in your browser, is never sent anywhere, and can be erased at any time."),
 ("هل الأرقام الرسمية في الموقع موثوقة؟",
  "Can I rely on the official figures on the site?",
  "ننشر الأرقام الرسمية فقط بعد التحقق منها على aicpa-cima.com أو nasba.org، ونذكر تاريخ التحقق. لكن الأنظمة تتغير، فراجع المصدر الرسمي قبل أي قرار أو دفع.",
  "We publish official figures only after verifying them on aicpa-cima.com or nasba.org, and we state the date verified. Rules change, so check the official source before any decision or payment."),
]


def gen_faq():
    body = []
    body.append('<h1><span class="ar">الأسئلة الشائعة عن امتحان CPA</span><span class="en">CPA frequently asked questions</span></h1>')
    body.append('<p class="sub"><span class="ar">أجوبة مباشرة عن أقسام الامتحان، وقسم التخصص، ودرجة النجاح، واللغة، والأهلية، والرسوم، وكيف تستخدم الموقع. الأرقام الرسمية تحققنا منها على مواقع AICPA وNASBA في ٢٥ ديسمبر ٢٠٢٦.</span>'
                '<span class="en">Direct answers on the exam sections, the Discipline choice, the passing score, language, eligibility, fees and how to use the site. Official figures verified on the AICPA and NASBA sites on 25 December 2026.</span></p>')
    body.append('<div class="chips">' + ''.join(
        '<a class="chip" href="#f%d">%d</a>' % (i, i) for i in range(1, len(Q) + 1)) +
        '<a class="chip" href="pdfs/faq.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>')
    for i, (qa, qe, aa, ae) in enumerate(Q, 1):
        body.append('<section class="sec" id="f%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                    '<div class="ar"><p>%s</p></div><div class="en"><p>%s</p></div></section>' % (i, esc(qa), esc(qe), aa, ae))
    body.append('<div class="note"><span class="ar">لم تجد سؤالك؟ راجع <a href="exams.html">صفحة الامتحان</a>، أو ابدأ من <a href="plan.html">خطة المذاكرة</a>، أو جرّب <a href="mock.html">المحاكي</a>.</span>'
                '<span class="en">Question not here? See the <a href="exams.html">exam page</a>, start with the <a href="plan.html">study plan</a>, or try the <a href="mock.html">simulator</a>.</span></div>')
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": qe,
            "acceptedAnswer": {"@type": "Answer", "text": ae}
        } for (qa, qe, aa, ae) in Q]
    }
    body.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    out = B.page('الأسئلة الشائعة عن امتحان CPA — إتقان CPA',
                 'أجوبة عن أشهر أسئلة امتحان CPA: الأقسام الستة، قسم التخصص، درجة النجاح ٧٥، اللغة، الأهلية، الرسوم، وكيف تستخدم الموقع.',
                 SITE + '/faq.html', ''.join(body))
    p = os.path.join(ROOT, 'faq.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('faq.html', os.path.getsize(p), 'questions', len(Q))
    pdf_from('faq.html', 'faq.pdf')


if __name__ == '__main__':
    gen_faq()
