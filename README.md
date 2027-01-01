# FIOS Learning

<img src="brand/fios-lockup-light.svg" alt="FIOS Learning" width="300">

**Grow what you know.** Free revision sites for Leaving Certificate Agricultural Science, Physics, Chemistry and Biology, and Junior Cycle Science, plus Transition Year Science modules, with a landing page where students pick their subject. *Fios* is the Irish word for knowledge.

- `index.html`: landing page with the teacher or student choice, the site totals, search across every subject, This Day in Science and seven subject cards. It is kept short on purpose
  - The welcome intro (the logo draws itself, then flies into the header) is the `WELCOME INTRO` block near the top of `index.html`. It plays once per visit in each browser tab and again on refresh, any click, key or scroll skips it, and it never plays for visitors who prefer reduced motion. To see it again, refresh the homepage. To remove it, delete that `<style>` and `<script>`
- `about/`: what FIOS Learning is, linked from the bottom of the homepage
- `lib/keyword.js`: the key word of the day on the Ag Science, Biology, Chemistry, Physics and Junior Cycle home pages. The words come from `search.json` and `search-j.json`
- `lib/simple-home.js` and `lib/simple.css`: the simple first page of Ag Science, Biology, Chemistry, Physics and Junior Cycle by chapter (short banner, chapters in groups, resource types, key word, useful links). Each course's `home()` still draws its parts and `simpleHome()` lays them out, so to change what shows on all five first pages, edit that one file. Groups start closed on phones and open on computers. `simple.css` also styles the picture cards on the teacher, student, Junior Cycle and AAC pages
- `brand/pic-*.svg`: the homepage's subject pictures as files, used on those pages. If a homepage picture changes, change its file too
- `ag/`: Agricultural Science site (32 chapters). `ag/planner/` is Plan my year for teachers: it builds a class-by-class plan from `ag/manifest.json` and `ag/exps.json`. Suggested classes per chapter, practical seasons and the IIS deadline (`IIS_DUE`, update it when each SEC brief comes out) are at the top of `ag/planner/planner.js`. School holiday dates for both planners are in `ty/planner/planner.js`. `ag/2027/` lists the resources for the specification that starts in September 2027 (sections `2027 specification` and `2027 marking schemes` in the manifest). It is built from `ag/spec2027.json`; add to it with `tools/add_ag_2027.py`
- `physics/`: Physics site (31 chapters)
- `chemistry/`: Chemistry site (26 chapters). `chemistry/teach/` has the teaching PowerPoints, built by `tools/chemistry_teach/`. `chemistry/planner/` is Plan my year: `planner.js` holds the suggested hours for each chapter (`HOURS`) and experiment (`LAB`) and makes the plan, and `page.js` is the page. It reads chapters from `manifest.json`, experiments from `exps.json`, and school holiday dates from `ty/planner/planner.js`. `#aac` is the Additional Assessment Component section. When a new SEC brief comes out, update `AACD`, `AACDT`, the `AAC…` lists and the "brief" tab in `chemistry/index.html`, and the PDFs `chemistry/f/351` to `353`, `370` and `371`
- `biology/`: Biology site (35 chapters), on the same page code as `ag/`. `biology/f/` has the printable PDFs and `biology/teach/` the teaching PowerPoints; `notes.json` and `slides.json` hold the on-screen notes and slides. All of its text, diagrams and slides are original to FIOS
- `jc/`: Junior Cycle Science site (37 chapters); printable pages live in `jc/q/`
- `ty/`: TY Science site. `ty/modules.json` holds the ten module plans; `ty/csi/` holds Module 2 (CSI: Forensic Science)'s lessons (PowerPoint, lesson plan, worksheet and activity for each) and teacher resources; `ty/_build/` has the scripts that generate them. `ty/missions/` holds the 41 one-off TY missions (physics, chemistry and biology): `missions.json` has the text for every mission page and the list of whole-programme files, and each `m01` to `m41` folder has its slides, worksheet, teacher guide, answers, at-home sheet and A3 poster. The passport, certificates and equipment lists in `programme/` cover Missions 1 to 11 only. Add or update missions with `tools/add_ty_missions.py`. `ty/bank/` is the TY resource bank (extra modules, short units and one-off lessons), one folder per set with a `set.json`; add or update a set with `tools/add_ty_set.py`, then run `tools/build_pages.py`. `ty/packs/` holds packs that work with every module (such as the portfolio and assessment pack); add or update one with `tools/add_ty_pack.py`. The home page in `ty/index.html` shows one type at a time (modules, one-off lessons, short units or missions) as a short list with a Show more button, so it stays short as sets are added: never list everything on it at once
- `jc-themes/`: Junior Cycle Science by Theme, the teacher planning site (12 units, 113 lesson cards). `jc-themes/programme/` explains how the programme works. The landing page adds its totals to the hero stats from `const JT` near the end of `index.html` (TY Science files are added the same way from `const TY`); `tools/build_pages.py` refreshes both
- `search.json` and `search-j.json`: the landing page's search index (Leaving Cert subjects, and Junior Cycle Science)
- `vendor/`: third-party code hosted on the site itself, so it still works when a school network blocks a CDN (pdf.js for the Ag Science, Physics, Chemistry and Biology document viewer)
- `brand/`: the FIOS Learning logo files (mark, flat mark for small sizes, lockups for light and dark backgrounds)

## Teacher and student views

The homepage asks "I'm a teacher" or "I'm a student". The choice is saved on the visitor's device only (`fios-mode` in localStorage, no login) and can be switched from the footer of any page.

- `teach/` is the teacher page: search, pick your course, My classes (topic tracker and pins, saved on the device), classroom tools and What's new.
  - What's new comes from `teach/new.json`. Add one line there whenever teachers get something new: `d` is the date it goes live, `t` a unique title, `s` one short sentence and `u` the address from the site root. The newest three show first, and anything added since a teacher's last visit is marked New.
  - `teach/tracker/` is the topic tracker. Classes and ticks are saved on the device only (`fios-classes`), and chapter lists come from each course's own data files.
  - The countdown timer and random name picker are in `lib/classroom.js`. Teachers open them from the teacher page, Teacher tools or Projector mode. Class names are kept (`fios-names`) only if the teacher ticks the box, and never leave the device.
- `learn/` is the student page: year picker, Study this next (the last chapter opened), the exam countdown and revision for 3rd and 6th Year. Other subjects are folded under the student's own.
- `junior/` lets anyone choose Junior Cycle Science by chapter (`jc/`) or by theme (`jc-themes/`).
- `aac/` asks which Leaving Cert subject (Biology, Chemistry or Physics) and opens that subject's AAC section at `#aac`. It is linked from the homepage. Update the three topics and final dates on it, and the date in the Physics AAC overview in `physics/index.html`, when new SEC briefs come out.
- `holidays/` is Holiday science: three quiz games and thirteen printable sheets for Halloween, Christmas, Easter and summer, for 1st, 2nd, 3rd year, TY, and each 5th and 6th year subject (48 sets). Pick a year, then a subject for 5th and 6th year, then a holiday. `holidays/#1st-easter` opens a set and `holidays/#1st-easter/quiz-1` opens one resource. `holidays.js` runs the picker, the quizzes and the print view, `sheet.css` styles the printed pages, and the quizzes and fact or fib are also PowerPoints in `holidays/files/`, and each set is one file in `holidays/sets/`, made by a builder that is kept outside this public repository because its files hold the teacher answers. Never add teacher answers for the sheets here.
- `parents/` is the page for parents, linked under the two homepage buttons. Parents pick a subject (Physics, Chemistry, Biology, Ag Science, Junior Cycle or TY), and every subject has the same layout: three questions to ask for each chapter or module (in `parents/physics.json`, `parents/biology.json` and so on), where to start, how to help, how the course is marked and key dates. `parents/#biology` opens a subject and `parents/#biology-05` opens it at chapter 5; older `parents/#ch08` links still open Physics. The page does not change the saved view itself, but its links open the student view unless the visitor has chosen the teacher view. Each subject's text and dates are in `S` in `parents/index.html`: update the dates each school year. Past dates are marked "Finished" automatically. If you add or rename a chapter, update the matching `.json` file.
- `site.js` carries the choice into every course page. Teacher view hides XP, levels and games, and adds Teacher tools (Share with class with a QR code, Pin to My classes, Projector mode, countdown timer, random name picker). Student view hides marking schemes, answer keys, lesson plans and teacher guides, including in search results. Ag's real SEC past exam questions stay visible to students as questions only: the marking scheme panel is removed. A shared link ends in `?as=student`, which opens it in the student view.
- The last page of every Biology activity and practical sheet (`biology/f/Activity-*.pdf`, `Practical-*.pdf`) is a teacher page with the answers. Student view opens the `-student.pdf` copy, which leaves that page out. After changing a sheet, run `python3 tools/biology_student_sheets.py`.
- `slides/` is the slide viewer. On phones and tablets, `site.js` opens every `.pptx` link on the site there instead of downloading it, because phones often have no app for PowerPoint files. Computers still download the file. New PowerPoints work automatically. `slides/pptx.js` reads the real `.pptx` in the browser and draws it (nothing is sent to another site), and `slides/viewer.js` runs the page: swipe, Previous and Next, tap to reveal, sounds and links. It covers what our PowerPoints use: if you start using something new in a PowerPoint, such as a pie chart, SmartArt or a gradient, check that slide at `slides/?f=path/to/file.pptx`. Its fonts are in `vendor/fonts/` and its unzip code is in `vendor/fflate-0.8.4/`.
- `chapterzip.js` is the "Download whole chapter" button on every Leaving Cert and Junior Cycle chapter, and "Download whole unit" on the `jc-themes/` unit pages. It makes the zip in the browser from the files linked on the page, so new files are included automatically and there are no zips to rebuild. In the student view it leaves out everything `site.js` hides.
- Seasonal looks: `site.js` checks the date and, while a look is on, loads `lib/season.js`, which dresses every page. Each look starts two weeks before its day, and the dates (Easter included) are worked out for every year, so there is nothing to update.

  | Look | On |
  | --- | --- |
  | `christmas` | 11 to 26 December |
  | `newyear` | 27 December to 6 January |
  | `patrick` | 3 to 17 March |
  | `easter` | two weeks before Easter Sunday to Easter Monday (from 18 March if it overlaps St Patrick's Day) |
  | `summer` | 1 June to 20 August |
  | `halloween` | 17 to 31 October |

  - Every page: top bar, browser tab icon, logo, page background, banners, neutral buttons, a scene above the footer, and the footer. Subject and chapter colours stay as they are, because they tell subjects and chapters apart. The homepage also gets a full scene, a greeting and a seasonal welcome intro.
  - The dates are in `seasonOn()` in `site.js`. The drawings, colours and greetings are in `S` in `lib/season.js`. Page colours are changed through the variables the pages already share (`--bg`, `--paper`, `--cream`, `--soft`, `--line`, `--head`, `--green`, `--navy`), so a new page that uses them is dressed automatically.
  - To see a look at any time, add `?season=halloween` to an address; `?season=auto` goes back to the date. Visitors can turn the decorations off in the footer (`fios-season` in localStorage). They never print, and nothing moves for visitors who prefer reduced motion. Pages in dark mode keep their dark background.
  - The slide viewer does not load `site.js`, so it reads the look that the last page left in `fios-season-now` (sessionStorage) and dresses its top bar only.
- The QR codes use `lib/qrcode.js` (qrcode-generator by Kazuhiko Arase, MIT licence).
- Hiding is not security: the site is public, so a student can still switch to the teacher view.
- The exam date for the student countdown is `EXAM` in `learn/index.html`. The paper dates for 3rd and 6th Years are in `PAPERS` beside it. Both are from the SEC's 2027 timetables: update them each year.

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
| Leaving Cert Ag Science | olive `#4f7d1f` |
| Leaving Cert Biology | plum `#8a2a62` |
| TY Science | purple `#6a3fa0` |

Chapter strand colours (for example Physics' "Modern physics" in red) are only for telling chapters apart inside a subject.

## Publishing with GitHub Pages

In the repo on GitHub, go to **Settings → Pages**, set the source to **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, and save. After a minute or two the site appears at `https://<your-username>.github.io/<repo-name>/`.

## Updating

The exam countdown date is set in `learn/index.html` (`var EXAM=[2027,5,9]`, where the month counts from 0, so 5 is June). Update it each year, with `PAPERS`, `EXAMTXT` and the dates in `parents/index.html`.

If you add or rename chapters, resources or key words in any Leaving Cert subject, `search.json` needs rebuilding from the subject's `manifest.json` and `defs.json` so the landing page search picks them up. For Biology, run `python3 tools/biology_index.py`, then `python3 tools/build_pages.py`. `tools/build_pages.py` rebuilds the overview pages and sitemap, and refreshes the numbers on the homepage, so run it after adding any files, lessons or modules.

## Visitor counter

The landing page has a visitor counter powered by GoatCounter (no cookies, no personal data). It stays hidden until `const GC=''` near the end of `index.html` is set to your GoatCounter code.
