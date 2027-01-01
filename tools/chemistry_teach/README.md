# LC Chemistry teaching PowerPoints

One deck per chapter, in `chemistry/teach/`. All text and drawings are original to FIOS. Photos are free-licence pictures from Wikimedia Commons, listed in `img/credits.json` and credited on the last slide of each deck.

- `deck.py`: theme and slide types (starter, flip cards, sort, label, worked example, vote, true or false, team board game, exam question and marking)
- `anim.py`: click-to-reveal animations. Every slide also works with the Next key alone.
- `chNN.py`: the content of each chapter
- `build.py`: puts a deck together
- `art/`: the drawing functions from the A3 posters. `render.js` turns the drawings into pictures.
- "Your turn" questions come from `chemistry/practice.json` and practicals from `chemistry/exps.json`, so edit them there.

1. `pip install python-pptx pillow lxml segno`. Set `PW` to a `playwright` module folder, and `ART_FONTS` to a CSS file that loads Source Sans 3.
2. `python3 build.py 5` (or `all`)
3. Render the deck and look at every slide.
4. `python3 register.py 5` (or `all`) adds it to the chapter page, Resource Finder data, search and overview pages.

`more.py` adds the second round of content to every deck (run after `extra.py`): new slides in `y1` to `y26`, the recap questions, extra "Spot the mistake" rows and slide order. Put a new slide in place with `d.at("Title of the slide before it")`.
