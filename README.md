# Leaving Cert Science Resources

Revision sites for Leaving Certificate Agricultural Science and Physics, with a landing page where students pick their subject.

- `index.html`: landing page with search across both subjects, exam countdown and key words of the day
- `ag/`: Agricultural Science site (32 chapters)
- `physics/`: Physics site (31 chapters)
- `search.json`: the landing page's search index (chapters, topics, resources and key words from both sites)

## Publishing with GitHub Pages

In the repo on GitHub, go to **Settings → Pages**, set the source to **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, and save. After a minute or two the site appears at `https://<your-username>.github.io/<repo-name>/`.

## Updating

The exam countdown date is set near the end of `index.html` (`const EXAM=[2027,5,9]`, where the month counts from 0, so 5 is June). Change it when the SEC publishes the 2027 timetable.

If you add or rename chapters, resources or key words in either subject, `search.json` needs rebuilding from the subject's `manifest.json` and `defs.json` so the landing page search picks them up.
