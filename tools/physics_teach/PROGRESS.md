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
- Chapter 1 (4 lessons), Chapter 2 (3), Chapter 3 (4)

## Flags for the teacher
- Ch 24 Semiconductors and Ch 31 Particle Physics: no matching 2025 sub-strand heading found.
- Ch 9 pressure: check whether it is in the 2025 specification.
