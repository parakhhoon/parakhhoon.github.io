"""Build the POLS&203 Final News Analysis and Report Student Guide.
v1.0 · 2026-12-01 · companion to build_ia2_203_guide.py (v1.4).

How it works
- News_Guide_Body.html holds every word students see on the page body.
- The page head, all styles and the tab script come from IA2_203_Guide_Template.html, so both guides look and behave the same.
- Dates, the policy link, the hosting note and the Pacific offset come from CONFIG in build_ia2_203_guide.py
  (read with ast, never executed), so the two guides cannot disagree.
- Draft build (default):   cd build/203 && python3 -I build_news_guide.py
    writes _draft/News_Guide_DRAFT.html (git-ignored).
- Release build:           python3 -I build_news_guide.py --release
    writes ../../203/news/index.html. Refuses to run on a forbidden string or a failed check.
- Every build writes news_links_report.md.
"""
import sys, os, re, ast, json
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
RELEASE = '--release' in sys.argv
VERSION = 'v1.0 · Dec 1, 2026 · built from News_Guide_Body.html'
PUBLISHED_NOTE = None  # not used

# ---- shared config, read (not run) from the IA #2 build script ----
src = open(os.path.join(HERE, 'build_ia2_203_guide.py')).read()
cfg = None
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'CONFIG' for t in node.targets):
        cfg = ast.literal_eval(node.value)
assert cfg, 'CONFIG not found in build_ia2_203_guide.py'

problems, notes = [], []
if not cfg['CANVAS_CHECKED']:
    problems.append('dates not checked against Canvas (CANVAS_CHECKED is False)')
notes.append('Canvas rubric for the final report: update it to the agreed 150-point rows before announcing the guide (the guide says Canvas governs).')
if not cfg['POLICY_URL']:
    notes.append('No shared POLS&203 policy link yet; the guide uses generic wording.')
if not cfg['HOSTING_OFFICIAL']:
    notes.append('Hosting address not confirmed official; the page carries an "unofficial" note.')

def short(iso):
    d = date.fromisoformat(iso)
    return d.strftime('%a %b ') + str(d.day)

tok = {}
tok['REPORT_SHORT'] = short(cfg['JOURNAL_ISO'])
tok['IA2_FINAL_SHORT'] = short(cfg['FINAL_ISO'])
tok['EXIT_SHORT'] = short('2026-12-06')
tok['REPORT_ISO'] = cfg['JOURNAL_ISO']
tok['PACIFIC_OFFSET'] = cfg['PACIFIC_OFFSET']
tok['VERSION_LINE'] = VERSION + ('' if RELEASE else ' · Draft for instructor review')
tok['HOSTING_NOTE'] = ('Course resource. Canvas and the assignment govern.' if cfg['HOSTING_OFFICIAL']
                       else 'Unofficial study guide. Canvas and the assignment govern.')
tok['INTEGRITY_GUIDE_URL'] = cfg['INTEGRITY_GUIDE_URL']
tok['POLICY_LINK'] = (f'<a href="{cfg["POLICY_URL"]}">POLS&amp;203 Plagiarism, Citation, and AI Use Policy</a>'
                      if cfg['POLICY_URL'] else 'Plagiarism, Citation, and AI Use Policy linked in your assignment')
rows = []
for iso, label, _, is_ia in cfg['DATES']:
    if iso >= '2026-12-05':
        d = short(iso)
        rows.append(f'<tr><td>{"<strong>"+d+"</strong>" if "Report" in label else d}</td><td>{label}</td></tr>')
tok['DEADLINE_ROWS'] = '\n'.join(rows)

# ---- shared head and script from the IA #2 template ----
T = open(os.path.join(HERE, 'IA2_203_Guide_Template.html')).read()
if T.startswith('<!--'): T = T.split('\n', 1)[1]
head = T[:T.index('<body>') + len('<body>')]
head = re.sub(r'<title>.*?</title>', '<title>Final News Analysis and Report Student Guide — POLS&amp;203 International Relations, Fall 2026</title>', head, flags=re.S)
script_shared = T[T.index('<script>'):T.index('/* in-tab jump links')]
script_own = '''/* Deadline (filled by the build script). 11:59 pm Pacific time; the offset is set in build_ia2_203_guide.py each term. */
var TZ='America/Los_Angeles', PST='@@PACIFIC_OFFSET@@';
function fmt(d){return d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',timeZone:TZ});}
function pday(d){return d.toLocaleDateString('en-US',{timeZone:TZ});}
function updateCountdown(){
  var now=new Date();
  function n(x,w){return x+' '+w+(x===1?'':'s');}
  var target=new Date('@@REPORT_ISO@@T23:59:00'+PST), ms=target-now, cls='countdown', big, detail;
  var when=fmt(target)+', 11:59 pm Pacific time';
  if(ms<=0){cls='countdown passed';big='Closed';detail='Was due '+when+'.';}
  else{
    var d=Math.floor(ms/86400000), h=Math.floor((ms%86400000)/3600000), m=Math.floor((ms%3600000)/60000);
    var left=(h>0?n(h,'hour')+', ':'')+n(m,'minute')+' left';
    big = pday(now)===pday(target) ? 'Due today: '+left : (d>=1 ? n(d,'day')+', '+n(h,'hour') : 'Due tomorrow: '+left);
    detail='Due '+when+' (check Canvas)';
  }
  var card='<div class="'+cls+'"><span class="cd-eyebrow">Final News Analysis and Report</span><span class="big">'+big+'</span><span class="cd-detail">'+detail+'</span></div>';
  [].forEach.call(document.querySelectorAll('.cd-grid'),function(el){if(el.innerHTML!==card)el.innerHTML=card;});
}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',updateCountdown);}else{updateCountdown();}
setInterval(updateCountdown,60000);
document.addEventListener('visibilitychange',function(){if(!document.hidden)updateCountdown();});
</script>
</body>
</html>
'''
body = open(os.path.join(HERE, 'News_Guide_Body.html')).read()
if body.startswith('<!--'): body = body.split('\n', 1)[1]
out_html = head + '\n' + body + '\n' + script_shared + script_own

used = set(re.findall(r'@@([A-Z0-9_]+)@@', out_html))
missing = used - set(tok)
if missing: sys.exit(f'template uses tokens with no value: {sorted(missing)}')
for k in used: out_html = out_html.replace(f'@@{k}@@', tok[k])

FORBIDDEN = ['1NwHwGWslbKLg6AuVm', '1oncpgb84', '14cwfJ5b', 'bit.ly', '[instructor', 'POLS&amp;202', 'POLS&202', '@@', 'class="flag"', '@spscc.edu', '@gmail.com']
for s in FORBIDDEN:
    if s in out_html: problems.append(f'forbidden string in output: {s!r}')
errs = []
if not out_html.rstrip().endswith('</html>'): errs.append('built file does not end with </html>')
if re.search(r'</?(em|i)\b', out_html): errs.append('italic tag found (standard: no italics)')
ids = re.findall(r'\bid="([^"]+)"', out_html)
dup = sorted({x for x in ids if ids.count(x) > 1})
if dup: errs.append(f'duplicate ids: {dup}')
if out_html.count('<section class="tab-panel') != 7: errs.append('expected 7 tab panels')
if errs: problems += errs

if problems:
    print('BUILD REFUSED. Resolve:'); [print(' -', p) for p in dict.fromkeys(problems)]; sys.exit(1)

if RELEASE:
    out_path = os.path.normpath(os.path.join(HERE, '..', '..', '203', 'news', 'index.html')); out = '203/news/index.html'
else:
    out_path = os.path.join(HERE, '_draft', 'News_Guide_DRAFT.html'); out = 'build/203/_draft/News_Guide_DRAFT.html'
os.makedirs(os.path.dirname(out_path), exist_ok=True)
open(out_path, 'w').write(out_html)

OPENED_URLS = {'https://sites.google.com/view/pols/home'}
links = re.findall(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', out_html, flags=re.S)
seen, lines = set(), ['# Links in the news guide (' + out + ')', '', '| Status | Link text | URL |', '|---|---|---|']
for url, text in links:
    if url.startswith('#') or url in seen: continue
    seen.add(url)
    st = 'opened 2026-11-25' if url in OPENED_URLS else ('internal link' if url == '../' else 'from the instructor\'s guidelines; not opened by Claude')
    lines.append(f'| {st} | {re.sub("<[^>]+>", "", text).strip()} | {url} |')
open(os.path.join(HERE, 'news_links_report.md'), 'w').write('\n'.join(lines) + '\n')
print(f'built {out} · {len(seen)} links (see news_links_report.md)')
for n_ in notes: print(' note:', n_)
