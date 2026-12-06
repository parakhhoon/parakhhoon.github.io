# MTPD Election Explorer

Interactive teaching tool for POLS&202 (Dr. Parakh Hoon, South Puget Sound Community College).
Shows how five layers of time (Multi-Temporal Political Development) and the institutions at each layer combine to produce an election result, for 2024, 2026 and 2028 (conditional), plus a 2028 Electoral College path calculator.

- **Live page:** https://parakhhoon.github.io/202/mtpd-explorer/
- **Version:** 3.16 · counts last checked December 3, 2026
- **Not a forecast.** Scenarios A/B/C come from the MTPD framework with odds set by judgment (January 2026). Paths are Electoral College arithmetic.

## Sources

Every number on the page comes from one of these. Items marked "check" on the page are not yet verified against a primary source.

| What | Source | Date |
|---|---|---|
| 2026 House and Senate results | AP 2026 election results (https://apnews.com/projects/elections-2026); NYT | AP as of Nov 25, 2026; NYT Nov 22, 2026 |
| Trump approval before the 2026 election | Silver Bulletin average; AP Voter Poll | Nov 2, 2026 |
| Party polarization 1949–2025 | Voteview DW-NOMINATE (https://voteview.com) | 2025 |
| Early 2025 signals | Kyle Kondik, Sabato's Crystal Ball (https://centerforpolitics.org/crystalball/) | 2025–26 |
| Florida 2026 results | AP (certified Nov 17, 2026); Florida canvassing commission | Dec 1, 2026 |
| Texas 2026 results (unofficial until the Dec 7, 2026 canvass) | Texas Secretary of State (https://electionresults.sos.state.tx.us/results.html); AP | Nov 4 and Nov 16, 2026 |
| Mid-decade maps | Texas Tribune; WLRN; Votebeat | Apr–Nov 2026 |
| 2024 electoral votes and 2020 allocation | National Archives (https://www.archives.gov/electoral-college) | 2024 |
| Nebraska winner-take-all bill | Nebraska Legislature, Unicameral Update (https://update.legislature.ne.gov/?p=38396) | Apr 8, 2025 |
| Candidates named for 2028 | Philadelphia Inquirer and Just the News (Republicans); TNND/WJLA (Democrats) | Nov 2026 |
| Framework and scenarios | MTPD Framework Core and MTPD 2028 Presidential Analysis (course files) | Jan 2026; v2 draft Dec 1, 2026 |
| Louisiana v. Callais and 2028 redistricting | ACS SCOTUS update (https://www.acslaw.org/scotus_update/louisiana-v-callais/); Bloomberg Law; NCSL/Stateline | Apr–June 2026 |
| 2028 Senate map | NBC News; Fox News Digital (as cited in the course deck) | Nov 2026 |
| Regional cultures | Colin Woodard, American Nations and later articles | 2011; 2024–26 |

## Keeping it accurate (update rule)

Update the page, the "Last checked" line and this README when any of these happens:
1. **A certification event:** Texas state canvass (Dec 7, 2026); final AP House count.
2. **A rule change:** Nebraska or Maine changes how it awards electoral votes; new court rulings on maps.
3. **Each quarter before IA #2 runs** (March and June 2027): check approval, candidates named, scenario trigger status.

For each update: change the number, change its source and date in both the page's Sources table and this README, bump the version, and write one line in the log below. GitHub history keeps every earlier version.

## Version log
- v3.10 (Dec 2, 2026): 2028 tab adds four control outcomes (unified D; D president + R House; R president + D Senate; unified R), each with what each arena needs, helps-if and reversed-if. House seat math in both House pathways (D can lose 41 of 259; R need a net gain of about 45). 2026 tab adds a Republican reading, "The floor that held." Callais facts corrected: AL, LA, TN redrew for 2026; GA says 2028; SC possible. Sources: Ohio 2026 (Acton, Brown); NCSL redistricting; Colorado (Bennet stays in Senate). Signposts are tracked quarterly in the course tracker (instructor doc).
- v3.9 (Dec 2, 2026): balanced 2028 tab. Matched Democratic and Republican pathways for President, Senate, House and candidate fit, each with seats and states, "helps if" conditions to watch in 2027, and a "reversed if" line. Scenario A/B/C conditions rewritten to look forward (2026 results marked as background). New factors: House battleground, candidate fit, maps after Callais. New places: MN, NH, VA (Republican reach); House battleground. Sources: Callais; 2028 Senate map.
- v3.3–v3.8 (Dec 2, 2026): forecast tests, 2028 names, Texas vs. Florida pathway, chain builder and IA #2 table (see GitHub history).
- v3.2 (Dec 2, 2026): sovereignty lens reframed as "sovereignty and turnout" (tribal nations as governments; citizens as voters). Added CIRCLE youth turnout, AARC/BSP Native voter poll via Brookings, Brennan Center tribal-land turnout gap, AZ-2 result, Cook Nov 9 House analysis.
- v3.1 (Dec 1, 2026): accessibility and layout stress test: no clipped or overflowing labels at 360/720/1000/1280 px in light and dark themes; all diagram text 12 px or larger; diagram scrolls sideways on phones; accent and muted colors raised to WCAG AA.
- v3 (Dec 1, 2026): path calculator with Nebraska/Maine districts and a winner-take-all switch; Sources and dates section.
- v2 (Dec 1, 2026): framework layer names; institutions at each time scale; Scenarios A/B/C; Florida and Texas.
- v1 (Dec 1, 2026): first release.

## v3.13 (Dec 3, 2026)
- Primaries coded informal (dotted) in both 2026 views, matching the class infographic (slide 2). Reverses the v3.12 change.
- 2026 path chips grouped and ordered the same way in both views: What happened, Why, What next, Compare.
- Republican-view chips drop the doubled "Why:" prefix.
- Sources stamp updated (was "Version 3.10, Dec 2").

## v3.12 (Dec 3, 2026)
- Fixes from review: Republican-view headline now says what Republicans hold and what they lost; House arithmetic reconciled in both 2026 views (R net -47, D net +44, 3 uncalled); Ohio's 2026 Senate winner is up again in 2028 (special election), not 2032; "52 of 234" now reads "Democrats now hold" (held plus flipped).
- Senate arithmetic: five Trump-state targets cannot reach a net gain of 6; Republican paths now add NH or CO, and the "Democratic president, Republican Senate" outcome needs a net +7 (Democratic vice president breaks ties).
- Primaries coded as a formal rule in both 2026 views; "Money did not decide it" retitled "Money and outside spending"; "Mid-decade maps backfired" retitled "mixed results" (AL, LA, TN seat effects not yet counted).
- Democratic view adds three paths matching the Republican view: Where the wave reached, Where Democrats fell short, Holding the gains. Referendum, Was it the war? and Early signals gain "Reversed if".
- Paths now separate "Questions to ask" from "Helps if (watch in 2027)"; 2026 paths link to their match in the other 2026 view.

## v3.11 (Dec 3, 2026)
- New tab "2026: Republican view": losses by arena (House by rating band, Senate flips, governors), what held, rival readings (referendum vs coalition slippage), and the way back (+45 House, +6/7 Senate). Loss lists are unofficial and marked to check against AP.
- Renamed the 2026 tab "2026: Democratic view"; each 2026 view links to the other.
- Pointer on non-2028 tabs to both parties' pathways.
- Added control outcome "Democratic president, Republican Senate" (now five control paths).

## v3.14 (Dec 3, 2026)
- No mid-word breaks in diagram labels ("Republica-ns"): words are never split; the label font shrinks to fit, and the Republican-view outcome title is shortened so phone labels stay at 12px or more.
- Dimmed (unselected) factors raised from 28% to 50% opacity so they stay readable in dark mode.
- Both 2026 views add "Test the readings (no side needed)": what evidence each reading predicts (referendum, coalition shift, maps, candidates), for students who do not identify with either party. The intro says students need not take a side.

## v3.16 (Dec 5, 2026)
- Republican view: the outcome panel now opens with the Republican reading in three testable claims (referendum, not realignment; the floor held where it was built; the losses can be won back) and names its rival (coalition slippage).
- IA #2 table: new row for the Republican view tab; the "floor that held" row now says it sits inside the Democratic view.
- Social-construction lens in the Republican view no longer attributes a framing to the parties as fact; it labels both as readings.
- Version stamps reconciled (footer said 3.10; Sources said 3.15). v3.15 changes were not logged here; see GitHub history.
- No counts changed. Texas canvass (Dec 7), MN-1 certification (Dec 8) and LA-5/LA-6 runoffs (Dec 12) still pending.
