# FIOS Learning

<img src="brand/fios-lockup-light.svg" alt="FIOS Learning" width="300">

**Grow what you know.** Free revision sites for Leaving Certificate Agricultural Science, Physics and Chemistry and Junior Cycle Science, plus Transition Year Science modules, with a landing page where students pick their subject. *Fios* is the Irish word for knowledge.

- `index.html`: landing page with the teacher or student choice, search across every subject and key words of the day
- `ag/`: Agricultural Science site (32 chapters)
- `physics/`: Physics site (31 chapters)
- `chemistry/`: Chemistry site (26 chapters)
- `jc/`: Junior Cycle Science site (37 chapters); printable pages live in `jc/q/`
- `ty/`: TY Science site. `ty/modules.json` holds the ten module plans; `ty/csi/` holds Module 2 (CSI: Forensic Science)'s lessons (PowerPoint, lesson plan, worksheet and activity for each) and teacher resources; `ty/_build/` has the scripts that generate them. `ty/missions/` holds the 11 one-off TY Physics Missions: `missions.json` has the text for every mission page and the list of whole-programme files, and each `m01` to `m11` folder has its slides, worksheet, teacher guide, answers, at-home sheet and A3 poster. `ty/bank/` is the TY resource bank (extra modules, short units and one-off lessons), one folder per set with a `set.json`; add or update a set with `tools/add_ty_set.py`, then run `tools/build_pages.py`
- `jc-themes/`: Junior Cycle Science by Theme, the teacher planning site (12 units, 112 lesson cards). The landing page adds its totals to the hero stats from `const JT` near the end of `index.html`, and TY Science's from `const TY`; `tools/build_pages.py` refreshes both
- `search.json` and `search-j.json`: the landing page's search index (Leaving Cert subjects, and Junior Cycle Science)
- `vendor/`: third-party code hosted on the site itself, so it still works when a school network blocks a CDN (pdf.js for the Ag Science, Physics and Chemistry document viewer)
- `brand/`: the FIOS Learning logo files (mark, flat mark for small sizes, lockups for light and dark backgrounds)

## Teacher and student views

The homepage asks "I'm a teacher" or "I'm a student". The choice is saved on the visitor's device only (`fios-mode` in localStorage, no login) and can be switched from the footer of any page.

- `teach/` is the teacher page: My classes (pins saved on the device), pick your course, search, classroom tools.
- `learn/` is the student page: year picker, Study this next (the last chapter opened), the exam countdown and revision for 3rd and 6th Year, chapters first for other years.
- `junior/` lets anyone choose Junior Cycle Science by chapter (`jc/`) or by theme (`jc-themes/`).
- `parents/` is the page for parents, linked under the two homepage buttons. It covers Leaving Cert Physics: three questions to ask for each chapter (in `parents/physics.json`), where to start, how the course is marked and key dates. `parents/#ch08` opens at chapter 8. It does not change the saved view itself, but its Physics links open the student view unless the visitor has chosen the teacher view. Update "Key dates" in `parents/index.html` each school year.
- `site.js` carries the choice into every course page. Teacher view hides XP, levels and games, and adds Teacher tools (Share with class with a QR code, Pin to My classes, Projector mode). Student view hides marking schemes, answer keys, lesson plans and teacher guides, including in search results. Ag's real SEC past exam questions stay visible to students as questions only: the marking scheme panel is removed. A shared link ends in `?as=student`, which opens it in the student view.
- The QR codes use `lib/qrcode.js` (qrcode-generator by Kazuhiko Arase, MIT licence).
- Hiding is not security: the site is public, so a student can still switch to the teacher view.
- The exam date for the student countdown is `EXAM` in `learn/index.html`. Change it when the SEC publishes the 2027 timetable.

## Colours

Every subject shares one base, so the site feels like one product:

- Top bar and footer: dark green `#173a24`. Page background: cream `#f7f5ee`. Text: navy `#14263f`.
- Subject label in the top bar and main buttons: gold `#ffd166`.

Each subject then has one accent colour, used for its badges in the Resource Finder, the kicker and buttons on its chapter or module pages, and its artwork:

| Subject | Accent |
| --- | --- |
| Junior Cycle Science | green `#23724a` |
| JC Science by Theme | indigo `#2b3f8c` |
| Leaving Cert Physics | blue `#1d4e89` |
| Leaving Cert Chemistry | ember `#a83a17` |
| Leaving Cert Biology (coming soon) | berry `#9c2a5f` |
| Leaving Cert Ag Science | olive `#4f7d1f` |
| TY Science | purple `#6a3fa0` |

Chapter strand colours (for example Physics' "Modern physics" in red) are only for telling chapters apart inside a subject.

## Publishing with GitHub Pages

In the repo on GitHub, go to **Settings → Pages**, set the source to **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, and save. After a minute or two the site appears at `https://<your-username>.github.io/<repo-name>/`.

## Updating

The exam countdown date is set in `learn/index.html` (`var EXAM=[2027,5,9]`, where the month counts from 0, so 5 is June). Change it when the SEC publishes the 2027 timetable.

If you add or rename chapters, resources or key words in any Leaving Cert subject, `search.json` needs rebuilding from the subject's `manifest.json` and `defs.json` so the landing page search picks them up.

After adding files, lessons, modules or a subject, run `python3 tools/build_pages.py`. It rebuilds the chapter and module overview pages and the sitemap, and refreshes the counts on the home, teacher and student pages.

## Adding Leaving Cert Biology

The homepage shows a "Coming soon" card for Biology. When the site is ready:

1. Put it in `biology/`, in the same format as `chemistry/` (`manifest.json`, `defs.json`, `exps.json` and so on), with its own saved-progress names so it does not share progress with another subject.
2. Add its rows to `search.json` with subject code `b`, and its chapter list as `ch.b`. The homepage card, search filter, key word of the day and course count then switch on by themselves.
3. Add it to the lists in `site.js` (`SUBJECTS` and the tab titles), `find/index.html`, `teach/index.html` and `learn/index.html`, next to Chemistry. The colour is `--bi` in `brand/hub.css`.
4. Add it to the "Subjects" list in the page footers, the homepage's description and "Who it's for" text, and the overview page menu in `tools/build_pages.py`.
5. Run `python3 tools/build_pages.py`, then check that the student view hides its marking schemes and answer keys.

## Visitor counter

The landing page has a visitor counter powered by GoatCounter (no cookies, no personal data). It stays hidden until `const GC=''` near the end of `index.html` is set to your GoatCounter code.
