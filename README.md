# FIOS Learning

<img src="brand/fios-lockup-light.svg" alt="FIOS Learning" width="300">

**Grow what you know.** Free revision sites for Leaving Certificate Agricultural Science and Physics and Junior Cycle Science, plus Transition Year Science modules, with a landing page where students pick their subject. *Fios* is the Irish word for knowledge.

- `index.html`: landing page with search across both subjects, exam countdown and key words of the day
- `ag/`: Agricultural Science site (32 chapters)
- `physics/`: Physics site (31 chapters)
- `jc/`: Junior Cycle Science site (37 chapters); printable pages live in `jc/q/`
- `ty/`: TY Science site. `ty/modules.json` holds the ten module plans; `ty/csi/` holds Module 2 (CSI: Forensic Science)'s lessons (PowerPoint, lesson plan, worksheet and activity for each) and teacher resources; `ty/_build/` has the scripts that generate them
- `jc-themes/`: Junior Cycle Science by Theme, the teacher planning site (12 units, 112 lesson cards). The landing page adds its totals to the hero stats from `const JT` near the end of `index.html` (TY Science files are added the same way from `const TY`)
- `search.json` and `search-j.json`: the landing page's search index (Leaving Cert subjects, and Junior Cycle Science)
- `brand/`: the FIOS Learning logo files (mark, flat mark for small sizes, lockups for light and dark backgrounds)

## Publishing with GitHub Pages

In the repo on GitHub, go to **Settings → Pages**, set the source to **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, and save. After a minute or two the site appears at `https://<your-username>.github.io/<repo-name>/`.

## Updating

The exam countdown date is set near the end of `index.html` (`const EXAM=[2027,5,9]`, where the month counts from 0, so 5 is June). Change it when the SEC publishes the 2027 timetable.

If you add or rename chapters, resources or key words in either subject, `search.json` needs rebuilding from the subject's `manifest.json` and `defs.json` so the landing page search picks them up.

## Visitor counter

The landing page has a visitor counter powered by GoatCounter (no cookies, no personal data). It stays hidden until `const GC=''` near the end of `index.html` is set to your GoatCounter code.
