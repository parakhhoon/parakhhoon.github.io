"""Build the POLS&203 IA #2 Student Guide from one template.
v1.3 · 2026-11-30 · adapted from the POLS&202 build_ia2_guides.py (v2.4) method.
v1.3: outline moved to Thu Dec 3 (instructor, Nov 30); Canvas points added (outline 20, final 100, exit interview 30,
      final report 150); Dec 8 due time confirmed 11:59 pm; schedule reworked. New BLOCKING check OUTLINE_CANVAS_UPDATED.
v1.1: dates checked against the Canvas schedule pasted Nov 29, 2026 (CANVAS_CHECKED = True);
      Thanksgiving row removed; schedule restarted from Nov 29; Canvas assignment titles used.

How it works
- IA2_203_Guide_Template.html holds every word students see. Text that depends on Canvas,
  the rubric, the AI policy, or an instructor decision sits behind an @@TOKEN@@.
- This script fills the tokens from CONFIG below and writes the guide.
- Draft build (default):   cd build/203 && python3 build_ia2_203_guide.py
    writes build/203/_draft/IA2_203_Guide_DRAFT.html (git-ignored, never published). Unresolved items show as yellow [VERIFY] flags.
- Release build:            python3 build_ia2_203_guide.py --release
    writes ../../203/index.html, the page GitHub Pages serves. Refuses to run while any BLOCKING item is unresolved,
    or if the output contains a forbidden string (POLS&202 policy IDs, bit.ly, placeholders).
- Every build also writes links_report.md: each link, its text, and whether it was opened.

To release: set the CONFIG values marked BLOCKING, save the 203 rubric as rubric_block.html
(an HTML fragment) in this folder, then run with --release.
"""
import sys, os, re, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
RELEASE = '--release' in sys.argv
VERSION = 'v1.4 · Dec 1, 2026 · built from IA2_203_Guide_Template.html'

# ======================= CONFIG: edit here =======================
CONFIG = {
    # BLOCKING: True after checking every date below against the Canvas schedule.
    # Checked Nov 29, 2026 against the instructor's pasted Canvas course summary.
    # Canvas shows nothing due Nov 24-29. Nov 30 screenshot: Dec 8 final report is due 11:59 pm (150 pts); IA#2 outline 20 pts, final 100 pts, exit interview 30 pts.
    'CANVAS_CHECKED': True,
    # Dates: (ISO date, label shown in table, short label for countdown list or None, is_IA2)
    'DATES': [
        ('2026-11-30', 'Canvas assignment: <strong>Why Israel is in deep trouble: John Mearsheimer with Tom Switzer</strong>, 11:59 pm (the A1 video)', 'Mearsheimer–Switzer assignment (A1 video)', False),
        ('2026-12-03', '<span class="chip ready">IA #2</span> <strong>Second Integrated Assignment: Outline</strong> (20 points), 11:59 pm. Extended from Wed Dec 2; Canvas shows the date that counts', 'IA #2 outline', True),
        ('2026-12-05', 'Late work submission form', 'Late work submission form', False),
        ('2026-12-06', 'Exit Interview &amp; Course Feedback (30 points), 11:59 pm', 'Exit Interview & Course Feedback', False),
        ('2026-12-07', '<span class="chip ready">IA #2</span> <strong>Second Integrated Assignment: Final</strong> (100 points), 11:59 pm Pacific (with the signed declaration, reflection and any AI log inside the document)', 'IA #2 final', True),
        ('2026-12-08', 'Final International News Analysis and Report (150 points), 11:59 pm', 'Final News Analysis and Report', False),
    ],
    'OUTLINE_ISO': '2026-12-03',
    'FINAL_ISO': '2026-12-07',
    'JOURNAL_ISO': '2026-12-08',
    'SCHEDULE': [
        ('Mon Nov 30 – Tue Dec 1', 'Make your copy of IA #2. Choose one Part A and one Part B question. Paste each prompt\'s step titles in as headings, and write a one-sentence claim for each essay. If you chose A1, watch the Mearsheimer–Switzer video (due Mon Nov 30).'),
        ('Tue Dec 1 – Wed Dec 2', 'Read your required sources and note pages, paragraphs and timestamps. Start the theory step of each essay using the Framework tab. Paste your relevant News Journal entries and forum posts under the right steps.'),
        ('Thu Dec 3', '<strong>Submit the outline</strong> (20 points): your headings, your two claims, and a source with a locator under each step. You may submit earlier.'),
        ('Fri Dec 4', 'Draft your Part A essay, one section per step.'),
        ('Sat Dec 5 – Sun Dec 6', 'Draft your Part B essay. Write both introductions and conclusions. Run the pre-submission check (How It\'s Graded tab). Late work submission form due Sat. Exit Interview due Sun.'),
        ('Mon Dec 7', 'Complete the declaration, the reflection and any AI log. <strong>Submit the final.</strong>'),
        ('Tue Dec 8', 'Final News Analysis and Report (150 points).'),
    ],
    # BLOCKING: the POLS&203 Plagiarism, Citation, and AI Use Policy. None = not created yet.
    # Never put a POLS&202 policy link here (handoff §4).
    'POLICY_URL': None,
    'INTEGRITY_GUIDE_URL': 'https://sites.google.com/view/pols/home',
    # Deadlines are 11:59 pm Pacific. Use -08:00 in Nov-Dec (PST) and -07:00 under daylight time. Change each term.
    'PACIFIC_OFFSET': '-08:00',
    # BLOCKING: True only after the instructor has changed the IA #2 outline due date to Thu Dec 3 in Canvas.
    # (Canvas still showed Dec 2 on Nov 30.) Canvas wins over this guide.
    'OUTLINE_CANVAS_UPDATED': True,
    # BLOCKING: True only after the instructor confirms SPSCC allows this address to be shown as a course resource.
    'HOSTING_OFFICIAL': False,
    # BLOCKING: set True after checking where the Doc puts the Works Cited and AI log pages.
    'DOC_STRUCTURE_CHECKED': True,   # Doc order checked Dec 1: essays, then workflow reflection and AI logs
    # BLOCKING: A2 and COP31's Nov 22 close. True = allow decisions adopted through the Nov 22
    # closing plenary (recommended); False = hold A2 to Nov 20; None = undecided.
    'A2_ALLOW_COP31_CLOSE': True,   # instructor default (Dec 1): allow through the Nov 22 close; she may reverse
    # BLOCKING: B2 step 2(a) CSIS locator. None = unconfirmed. Set to the student-facing text
    # once checked against the CSIS PDF (web text ties Table 5 to Russia).
    'B2_CSIS_LOCATOR_TEXT': 'Cite the CSIS table or page you rely on.',
    # BLOCKING: confirm whether Taiwan appears in either Sept 2026 summit document (B2 step 2b).
    'B2_TAIWAN_CHECKED': True,
    # BLOCKING: set True after opening these in a browser (Claude could not render them).
    'UNOPENED_LINKS_CHECKED': True,   # ICC and ICRC links removed from the guide Dec 1 (could not be opened)
    # NOTE flags: reminders about the assignment Doc. They never block a release; they are
    # stripped from the release build and printed as a to-do list.
    'DOC_PATCHED': {
        'cutoff': False,     # cutoff line added to A1, A3, B2 in the Doc
        'a1_parts': False,   # A1 "three parts" -> five
        'a3_list': False,    # duplicate 2021 Required Sources removed
        'b1_vdem': False,    # B1 required source -> V-Dem 2026
        'reflect': False,    # reflection Q3 reworded
    },
}
# Links opened by Claude on 2026-11-25 (WebFetch). Everything else: open before release.
OPENED = {
    'https://www.icj-cij.org/case/192', 'https://unep.org/en/publications/report/emissions-gap-report-2026',
    'https://unfccc.int/cop31', 'https://unfccc.int/cop30/belem-political-package',
    'https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a',
    'https://www.anthropic.com/news/disrupting-AI-espionage',
    'https://www.cirsd.org/en/horizons/horizons-winter-2023--issue-no22/ten-alternative-futures--for-us-china-relations',
    'https://www.csis.org/analysis/2026-national-defense-strategy-numbers-radical-changes-moderate-changes-and-some',
    'https://www.v-dem.net/documents/75/V-Dem_Institute_Democracy_Report_2026_lowres.pdf',
    'https://www.mfa.gov.cn/eng./xw/zyxw/202611/t20261119_12063139.html',
    'https://www.mfa.gov.cn/mfa_eng./xw/zyxw/202611/t20261119_12063224.html',
    'https://www.whitehouse.gov/fact-sheets/2026/09/fact-sheet-president-donald-j-trump-advances-a-fair-and-reciprocal-relationship-with-china-while-hosting-historic-state-visit/',
    'https://www.fmprc.gov.cn/mfa_eng/xw/zyxw/202609/t20260926_12031663.html',
    'https://www.wri.org/un-climate-change-conference-resource-hub',
    'https://www.chathamhouse.org/2025/10/what-can-cop30-achieve-following-us-withdrawal-and-underwhelming-climate-plans',
    'https://tnsr.org/category/special-issue-cyber-competition/',
    'https://sites.google.com/view/pols/home',
}
UNRENDERED = {  # tried, could not render in this session
    'https://www.icc-cpi.int/palestine': 'site returned an error to the fetch tool',
    'https://ihl-databases.icrc.org/en/customary-ihl/v1': 'JavaScript app; content not visible to the fetch tool',
    'https://www.youtube.com/watch?v=SfahCQYDSCI': 'rate-limited; check captions',
    'https://youtu.be/hHbfxkkno10': 'rate-limited; check captions',
}
FORBIDDEN = ['1NwHwGWslbKLg6AuVm', '1oncpgb84', '14cwfJ5b', 'bit.ly', '[instructor', 'POLS&amp;202', 'POLS&202', '@@', 'class="flag"']
# =================================================================

problems, notes = [], []

def flag(text, blocking=True):
    """Draft: visible yellow flag. Release: blocking -> recorded as a problem; note -> stripped."""
    if RELEASE:
        (problems if blocking else notes).append(text)
        return ''
    return f'<span class="flag">[VERIFY: {html.escape(text)}]</span>'

from datetime import date
def short(iso):
    d = date.fromisoformat(iso)
    return d.strftime('%a %b ') + str(d.day)

C = CONFIG
tok = {}
tok['VERSION_LINE'] = VERSION + (' · Draft for instructor review' if not RELEASE else '')
tok['OUTLINE_SHORT'] = short(C['OUTLINE_ISO'])
tok['FINAL_SHORT'] = short(C['FINAL_ISO'])
tok['JOURNAL_SHORT'] = short(C['JOURNAL_ISO'])
tok['OUTLINE_ISO'] = C['OUTLINE_ISO']
tok['FINAL_ISO'] = C['FINAL_ISO']
tok['DATES_FLAG'] = flag('IA #2 outline is Thu Dec 3 (instructor decision, Nov 30) but Canvas still shows Wed Dec 2; change the Canvas due date and announce it, then set OUTLINE_CANVAS_UPDATED') if not C['OUTLINE_CANVAS_UPDATED'] else '' if C['CANVAS_CHECKED'] else flag('dates are from the syllabus via the handoff; check every date against the 203 Canvas schedule, and add any weekly items (quizzes, Perusall) Canvas lists')

rows = []
for iso, label, _, is_ia in C['DATES']:
    d = short(iso)
    rows.append(f'<tr><td>{"<strong>"+d+"</strong>" if is_ia else d}</td><td>{label}</td></tr>')
tok['DEADLINE_ROWS'] = '\n'.join(rows)
tok['SCHEDULE_ROWS'] = '\n'.join(f'<tr><td>{w}</td><td>{d}</td></tr>' for w, d in C['SCHEDULE'])
tok['DUE_JS'] = json.dumps([[iso, sl] for iso, _, sl, _ in C['DATES'] if sl])

if C['POLICY_URL']:
    tok['POLICY_LINK'] = f'<a href="{C["POLICY_URL"]}">POLS&amp;203 Plagiarism, Citation, and AI Use Policy</a>'
else:
    tok['POLICY_LINK'] = 'The Plagiarism, Citation, and AI Use Policy linked in your assignment' + flag('no shared POLS&203 policy link yet; generic wording used. Share the 203 policy, replace the POLS&202-era links in the Doc and Canvas, then set POLICY_URL', blocking=False)
tok['INTEGRITY_GUIDE_URL'] = C['INTEGRITY_GUIDE_URL']
tok['PACIFIC_OFFSET'] = C['PACIFIC_OFFSET']
tok['HOSTING_NOTE'] = ('Course resource. Canvas and the IA #2 assignment govern.' if C['HOSTING_OFFICIAL']
                       else 'Unofficial study guide. Canvas and the IA #2 assignment govern.')
if not C['HOSTING_OFFICIAL']:
    flag('hosting: instructor has not confirmed that SPSCC allows this address as a course resource; the page carries an "unofficial" note until HOSTING_OFFICIAL is set', blocking=False)
tok['DOC_STRUCTURE_FLAG'] = '' if C['DOC_STRUCTURE_CHECKED'] else flag('check where the IA #2 Doc puts the Works Cited relative to the AI log pages; adjust the wording')

a2 = C['A2_ALLOW_COP31_CLOSE']
if a2 is True:
    tok['A2_CUTOFF'] = '<strong>For A2 only, you may use COP31 decisions adopted through the closing plenary on Nov 22.</strong> Nothing after that.'
elif a2 is False:
    tok['A2_CUTOFF'] = '<strong>Hold A2 to Nov 20.</strong> Use the draft texts and reporting dated Nov 20 or earlier, and say that the final decisions came after the cutoff.'
else:
    tok['A2_CUTOFF'] = '<strong>For A2 only, you may use COP31 decisions adopted through the closing plenary on Nov 22.</strong> Nothing after that. ' + flag('instructor decision: allow COP31 decisions through the Nov 22 close (shown, recommended) or hold A2 to Nov 20')

if C['B2_CSIS_LOCATOR_TEXT']:
    tok['B2_CSIS_LOCATOR'] = C['B2_CSIS_LOCATOR_TEXT']
else:
    tok['B2_CSIS_LOCATOR'] = 'Use the CSIS tables and pages the prompt names. ' + flag('CSIS web text ties Table 5 to Russia, not China; check Tables 2 and 5 and pp. 5 and 11 against the CSIS PDF, then set B2_CSIS_LOCATOR_TEXT')

tok['B2_TAIWAN_FLAG'] = '' if C['B2_TAIWAN_CHECKED'] else flag('fetch of both Sept 2026 documents found no mention of Taiwan in either; if confirmed, the prompt\'s "for example, Taiwan" in step 2(b) does not work with the linked sources')
tok['A1_LINKS_FLAG'] = '' if C['UNOPENED_LINKS_CHECKED'] else flag('ICC and ICRC pages could not be rendered in the build session; open both before release')

P = C['DOC_PATCHED']
tok['CUTOFF_FLAG'] = '' if P['cutoff'] else flag('Doc: A1, A3 and B2 have no cutoff line; add "Evidence cutoff: November 20, 2026. Events after that date earn no extra credit."', blocking=False)
tok['A1_PARTS_FLAG'] = '' if P['a1_parts'] else flag('Doc: change "divided into three parts" to "five steps"', blocking=False)
tok['A3_LIST_FLAG'] = '' if P['a3_list'] else flag('Doc: delete the second A3 "Required Sources" list; once it is gone, this note can go too', blocking=False)
tok['B1_VDEM_FLAG'] = '' if P['b1_vdem'] else flag('Doc: B1 required sources list V-Dem 2024 and 2025; replace with the 2026 report', blocking=False)
tok['REFLECT_FLAG'] = '' if P['reflect'] else flag('Doc: reword reflection Q3 to compare IA #2 with IA #1; once fixed, cut this paragraph', blocking=False)

rub = os.path.join(HERE, 'rubric_block.html')
if os.path.exists(rub):
    tok['RUBRIC_BLOCK'] = open(rub).read()
else:
    tok['RUBRIC_BLOCK'] = ('<div class="card navy"><div class="hd">The rubric</div><p style="margin:0;">The criteria and points for IA #2 are in Canvas. '
                           + flag('203 rubric not received; save it as rubric_block.html (criteria, points, what each rewards). Handoff §5: the Canvas Part B rows do not fit B1/B2 and Part A "Excellent" requires a visualization the prompts never ask for. Decide before release')
                           + '</p></div>')

# ---------- fill ----------
T = open(os.path.join(HERE, 'IA2_203_Guide_Template.html')).read()
if T.startswith('<!--'): T = T.split('\n', 1)[1]
used = set(re.findall(r'@@([A-Z0-9_]+)@@', T))
missing = used - set(tok)
if missing: sys.exit(f'template uses tokens with no value: {sorted(missing)}')
for k in used: T = T.replace(f'@@{k}@@', tok[k])

if RELEASE:
    for s in FORBIDDEN:
        if s in T: problems.append(f'forbidden string in output: {s!r}')
    if problems:
        print('RELEASE REFUSED. Resolve:'); [print(' -', p) for p in dict.fromkeys(problems)]; sys.exit(1)
    out_path = os.path.normpath(os.path.join(HERE, '..', '..', '203', 'index.html'))
    out = '203/index.html'
else:
    out_path = os.path.join(HERE, '_draft', 'IA2_203_Guide_DRAFT.html')
    out = 'build/203/_draft/IA2_203_Guide_DRAFT.html'

def check_built(t):
    errs = []
    if not t.rstrip().endswith('</html>'): errs.append('built file does not end with </html>')
    if '@@' in t: errs.append('unfilled @@ token')
    if re.search(r'</?(em|i)\b', t): errs.append('italic tag found (standard: no italics)')
    ids = re.findall(r'\bid="([^"]+)"', t)
    dup = sorted({x for x in ids if ids.count(x) > 1})
    if dup: errs.append(f'duplicate ids: {dup}')
    if t.count('<section class="tab-panel') != 7: errs.append('expected 7 tab panels')
    return errs
errs = check_built(T)
if errs: sys.exit('BUILD CHECK FAILED: ' + '; '.join(errs))
os.makedirs(os.path.dirname(out_path), exist_ok=True)
open(out_path, 'w').write(T)

# ---------- links report ----------
links = re.findall(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', T, flags=re.S)
seen, lines = set(), ['# Links in the guide (' + out + ')', '', '| Status | Link text | URL |', '|---|---|---|']
for url, text in links:
    if url.startswith('#') or url in seen: continue
    seen.add(url)
    st = 'opened 2026-11-25' if url in OPENED else ('NOT RENDERED: ' + UNRENDERED[url] if url in UNRENDERED else 'open before release')
    lines.append(f'| {st} | {re.sub("<[^>]+>", "", text).strip()} | {url} |')
open(os.path.join(HERE, 'links_report.md'), 'w').write('\n'.join(lines) + '\n')

print(f'built {out} · {len(seen)} links (see links_report.md)')
if RELEASE and notes:
    print('Doc reminders still open (not blocking):'); [print(' -', n) for n in notes]
