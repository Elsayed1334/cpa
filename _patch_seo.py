import re
src = open('/downloads/cia/make_seo.py', encoding='utf-8').read()

src = src.replace("SITE = 'https://cia.itqan-ifrs.com'", "SITE = 'https://cpa.itqan-ifrs.com'")
src = src.replace("import build as B", "import build as B\nfrom topics import PARTS as TP")

old_parts = re.search(r"PARTS = \{1:.*?\}\n", src, re.S).group(0)
src = src.replace(old_parts, "PARTS = {p['n']: (p['ar'], p['en']) for p in TP}\n")

old_topics = re.search(r"def topics\(\):.*?return out\n", src, re.S).group(0)
new_topics = '''def topics():
    out = []
    for p in TP:
        for sec in p['sections']:
            for t in sec['topics']:
                slug = t[0]
                f = os.path.join(ROOT, 'data', slug + '.json')
                if not os.path.exists(f):
                    continue
                d = json.load(open(f, encoding='utf-8'))
                out.append({'slug': slug, 'part': p['n'], 'ar': d['ar']['title'], 'en': d['en']['title'],
                            'sub_ar': d['ar']['sub'], 'sub_en': d['en']['sub']})
    return out
'''
src = src.replace(old_topics, new_topics)

src = src.replace('"name": "Itqan CIA", "item": SITE + "/"', '"name": "Itqan CPA", "item": SITE + "/"')
src = src.replace('"name": "Itqan CIA", "url": SITE + "/"', '"name": "Itqan CPA", "url": SITE + "/"')
src = src.replace('"name": "Itqan CIA", "alternateName": "إتقان CIA"', '"name": "Itqan CPA", "alternateName": "إتقان CPA"')
src = src.replace('"name": "Certified Internal Auditor (CIA)"', '"name": "Uniform CPA Examination (CPA)"')
src = src.replace('"description": "Free Arabic and English study site for the IIA Certified Internal Auditor (CIA) exam."',
                  '"description": "Free Arabic and English study site for the Uniform CPA Examination."')
src = src.replace('"name": "CIA exam preparation — Arabic and English"', '"name": "CPA exam preparation — Arabic and English"')
src = src.replace('"description": "Full coverage of the three CIA parts: 27 topics, explained questions, a 954-question bank, a timed mock exam, flashcards, a glossary and PDFs."',
                  '"description": "Full coverage of the six CPA sections: 34 topics, explained questions, a question bank, a timed mock exam, flashcards, a glossary and PDFs."')
src = src.replace("('mock.html', 'CIA timed mock exam', 'A timed mock exam for the three CIA parts with explained answers.')",
                  "('mock.html', 'CPA timed mock exam', 'A timed mock exam across the six CPA sections with explained answers.')")
src = src.replace("('cards.html', 'CIA flashcards and quick quiz', 'Term flashcards and a ten-question quick quiz for the CIA exam.')",
                  "('cards.html', 'CPA flashcards and quick quiz', 'Term flashcards and a ten-question quick quiz for the CPA exam.')")
src = src.replace('"isPartOf": {"@type": "Course", "name": "Itqan CIA", "url": SITE + "/"}',
                  '"isPartOf": {"@type": "Course", "name": "Itqan CPA", "url": SITE + "/"}')
src = src.replace("if 'ItqanCIAOrg' in s", "if 'ItqanCPAOrg' in s")

open('/downloads/cpa/make_seo.py', 'w', encoding='utf-8').write(src)
for probe in ['cpa.itqan', 'Itqan CPA', 'Uniform CPA', 'TP', 'CIA']:
    print(probe, src.count(probe))
