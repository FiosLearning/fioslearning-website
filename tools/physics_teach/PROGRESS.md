# LC Physics teaching resources – progress

User's choices (16 Dec 2026): keep the site's 31 chapters; tag each lesson with the 2025 specification
(strand headings only, e.g. "Strand 2.3 …", plus experiment outcome codes from exps.json); 60-minute lessons;
lesson plans in Word + PDF; go straight through all 31 chapters, pushing each as it is finished.

## Method for each chapter
1. Read the chapter's FIOS revision notes text: /tmp/txt/physics__f__NNN.pdf.txt (re-extract with pdftotext if /tmp was cleared).
   Revision notes file per chapter is in physics/manifest.json (section "Revision Notes").
2. Write tools/physics_teach/chNN.py (CH dict; lessons with starter, blocks, exit, homework, support, stretch, misconceptions).
   Each lesson: starter 5 + intentions 2 + blocks (sum 48) + exit 5 = 60. Content only from the notes or standard physics.
   Experiments: use lab.labfrom(n, minutes) so slides match physics/exps.json.
3. python3 pt.py NN ; python3 preview.py NN (look at /tmp/pvNN/sheet*.png) ; python3 register.py NN
4. Commit and push.

## Strand map used (2025 spec sub-strand headings)
1 Unifying strand · 2–4 Strand 2.3 (and 2.4) · 5–6 1.1 · 7 1.2/Unifying modelling · 8 1.2 · 9 1.5 (pressure: check) · 10 1.4 ·
11 1.6 · 12 1.3 · 13–14 2.1 · 15 2.2/2.3 · 16 2.5/2.6 · 17 2.4/2.6/2.7 · 18 3.1/3.2 · 19 3.2 · 20–23 3.3 · 24 none found ·
25 3.4 · 26 3.5 · 27 3.6 · 28 4.1/4.2 · 29 4.3/4.4 · 30 4.5/4.6 · 31 none found

## Done
- Chapters 1–31 done (all)

## Flags for the teacher
- Ch 24 Semiconductors and Ch 31 Particle Physics: no matching 2025 sub-strand heading found.
- Ch 9 pressure: exps.json tags Experiment 25 as outcome 1.2, so pressure is in Strand 1.2.

## 2025 sub-strand headings (checked against the NCCA specification PDF, 16 Dec 2026)
2.1 The transfer of heat energy and temperature change · 2.2 Travelling waves as models of disturbances transferring energy without transferring matter ·
2.3 Wave behaviour caused by the interaction of waves with their environment · 2.4 Electromagnetic Energy · 2.5 Sound Energy ·
2.6 Principle of superposition of waves · 2.7 Wave effects · 3.1 Charge interactions · 3.2 Modelling electric fields · 3.3 Electric circuits ·
3.4 Magnetic fields around permanent and temporary magnets · 3.5 The force experienced by a current-carrying conductor in a magnetic field ·
3.6 Induced potential difference and the generator effect · 4.1 The electron · 4.2 Photoelectric emission and X-Ray production ·
4.3 Early models of the atom · 4.4 Radioactivity · 4.5 Mass energy equivalence · 4.6 Harnessing energy from nuclear processes

## Further flags found while building Chapters 14–31 (16 Dec 2026)
- Ch 25: the FIOS notes give Oersted's discovery as 1819 on one slide and 1820 on another; the teaching slides give no date (note asks teacher to check).
- Ch 31: the FIOS notes say the slides date antihydrogen at CERN as 1955; this looks wrong and is not used in the teaching slides (note asks teacher to check).
- Ch 19: E = V ÷ d is marked "extra" in the FIOS notes; it appears only as an optional point.
- Ch 24 and Ch 31: tagged "No 2025 sub-strand heading matches … check against your scheme". Experiment 19 keeps its exps.json outcome (3.3).
- Expected-result graphs (Ch 22, 24, 29, 30) are labelled "Expected" or "Schematic"; the curve shapes follow the FIOS notes and exps.json, not measured data.

## Review of Chapters 1–10 (17 Dec 2026)
- Builder: every slide now has teacher notes (timing + plan line + prompt); lesson plans gain a "Teaching notes: key content" section; overview cards show each lesson's experiment or first intention; definition cards capped in height. All 31 chapters rebuilt with the new builder.
- Ch 3: prism diagram (90° and 180°). Ch 4: three-ray diagrams for converging and diverging lenses, rays numbered. Ch 5: rise/run triangle drawn in the wrong place on the slope graph (fixed). Ch 6: new Lesson 5 for Experiment 10 (simple pendulum, HL), which was listed in the spec links but not taught; v-label fix. Ch 8: new slide showing F = ma as a special case of the second law (an intention with no slide); teacher note on the spacecraft example. Ch 9: buoyancy diagram. Ch 10: stretch question no longer needs an electricity price; legend moved.
- Spec heading wording aligned with the NCCA PDF (Modelling in Physics; Electromagnetic Energy; cross-cutting themes Technology, Health, Sustainability confirmed).

## Review of Chapters 11–31 (2026-12-17)

Every slide in Chapters 11–31 was looked at as a rendered contact sheet; calculations recalculated; wording checked against the FIOS notes.

- Ch 11: geostationary height corrected to about 36 000 km above the equator (4.2 × 10⁷ m from the centre). FIOS notes give 37 000 km: FLAG for review; teacher note added. "4^1.5" rewritten as √(4³) = 8.
- Ch 13: Experiment 11 now shows the expected calibration-curve shape (shape only, no invented data).
- Ch 14: worked-example title "Ice to steam" corrected to "Water to steam"; heating-curve labels moved clear of the line.
- Ch 15: Doppler diagram labels moved clear of the wavefronts.
- Ch 16: Experiment 36 now shows the expected f against 1/l graph (straight line through the origin).
- Ch 22: resistivity formula slide now states R ∝ l and R ∝ 1/A (a learning intention had no slide).
- Ch 24: npn transistor description matched to the notes (two thicker, heavily doped n-type pieces).
- Ch 25: electromagnet slide now has a solenoid-on-soft-iron diagram; loop pole wording simplified.
- Ch 29: missing "Th" symbol added to the α-decay answer (²³⁴₉₀Th).
- Ch 12, 17–21, 23, 26–28, 30, 31: no changes needed. All worked answers recalculated and correct.

Checks after rebuild: 1,553 slides all with speaker notes; 110 lesson-plan PDFs all with "Teaching notes: key content"; manifest lists 251 teaching files, none missing, none unlisted; no feedback email in the repo.

## Worked-example upgrade (December 2026)
- Each chapter has `weNN.py`: `art()` draws original labelled diagrams (img/weNN_*.png) and `WE` lists the worked examples.
- `pt.py` merges them with `merge_we()`: `rep=` replaces an existing example, `after=` inserts after a block, `L=0` puts it in the "Extra practice" section at the end of the deck.
- Minutes come out of practice blocks so every lesson still totals 60 minutes; the lesson plans are rebuilt to match.
- Each worked example reveals one step per click, then a "Your turn" slide with the answer on click. HL examples carry a gold "Higher Level" badge.
- 190 worked examples across 31 chapters (5 to 8 each). All calculations re-checked by script.
- Rebuild: `python3 pt.py all && python3 register.py all`.

## Teaching decks reread and +25% content (Jan 2027)
- ext.py adds per-lesson Key words (with simple English), Watch out (common mistakes) and 4-option Quick quiz slides, taken from defs.json / quiz.json, fitted inside the 60-minute lesson timing.
- pt.py review(): Chapter review section per deck (key formulae, physics in the news, remaining key words, more common mistakes, chapter quiz).
- ch13: added fourth thermometric property (constant-volume gas) to match the lesson intention.
- Full content reread (all 31 chapters) + codespell/pyspellchecker: no other errors. Every deck is +25% to +37% slides.
