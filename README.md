# POLS&203 student guides (GitHub Pages)

Student-facing guides for POLS&203 International Relations, Fall 2026. Public by design: no student data lives here. These are unofficial study guides; Canvas and the assignment instructions govern.

| Section | Live URL (after Pages is enabled) |
|---|---|
| Landing page | https://parakhhoon.github.io/ |
| IA #2 Student Guide | https://parakhhoon.github.io/203/ |
| Final News Analysis and Report Student Guide | https://parakhhoon.github.io/203/news/ |
| POLS&202 MTPD Election Explorer | https://parakhhoon.github.io/202/mtpd-explorer/ |

The POLS&202 guides stay at https://parakhhoon.github.io/pols202-ia-guides/.

## Layout

- `build/203/IA2_203_Guide_Template.html`: the master template for the IA #2 guide. It also supplies the head, styles and tab script for the news guide.
- `build/203/build_ia2_203_guide.py`: fills the IA #2 template from CONFIG and writes `203/index.html`.
- `build/203/rubric_block.html`: the IA #2 rubric table, inserted by the build.
- `build/203/News_Guide_Body.html`: the page body of the news guide.
- `build/203/build_news_guide.py`: builds `203/news/index.html`. It reads dates and the policy link from CONFIG in `build_ia2_203_guide.py`, so the two guides agree.
- `203/`, `203/news/`: built output. Do not hand-edit; the next build overwrites it.
- `index.html`: landing page linking the guides.
- `202/mtpd-explorer/`: the MTPD Election Explorer, a single hand-maintained page (not built by a script). Its own README lists sources and the update rule.

## Update each term

1. Edit the template, body or script (never the built files). Update CONFIG in `build_ia2_203_guide.py`: dates, the schedule, the policy link and the `PACIFIC_OFFSET` (-08:00 in Nov-Dec, -07:00 under daylight time).
2. Draft build: `cd build/203 && python3 -I build_ia2_203_guide.py && python3 -I build_news_guide.py` (writes git-ignored drafts with yellow flags).
3. Release build: add `--release` to each command. A blocking item or a forbidden string stops it.
4. Check each built file ends with `</html>`.
5. Commit and push to `main`. Pages republishes in about a minute.
6. Open the live URLs and check the tabs and the countdowns.
