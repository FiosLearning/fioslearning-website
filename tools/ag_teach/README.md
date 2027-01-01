# LC Ag Science teaching PowerPoints

One deck per chapter. `tpl.js` holds the ready-made slide types used by every chapter except 19 (cards, charts, votes, sorts, exam questions). `lib.js` holds the theme and slide helpers, `chNN.js` the content, `animate.py` the click-to-reveal answers, `img/NN/` the photos (free licences, credited on the last slide).

1. `npm install pptxgenjs react react-dom react-icons sharp` in a folder outside the repo, and point `NODE_PATH` at its `node_modules`. `PPTX_SKILL` must point at a folder holding `scripts/apply_theme.js`.
2. `node chNN.js ../../ag/teach/chNN-teaching-slides.pptx`
3. Render the deck and look at every slide.
4. `python3 register.py NN` adds it to the chapter page, Resource Finder data, search and overview pages.

`t.explain()` builds a model answer step by step (question, 3 or 4 linked ideas, full answer). A chapter with its own code (19) can borrow these slide types with `meta.use`. Short last rows stretch to fill the slide, so a row never looks like an item is missing.
