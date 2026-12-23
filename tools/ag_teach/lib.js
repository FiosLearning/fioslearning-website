/* Slide builder for the LC Ag Science teaching PowerPoints.
   Each chNN.js calls deck({...}) then the slide helpers below. Any shape whose objectName starts
   "Reveal N" is hidden until click N (animate.py adds the click animation after the file is written). */
const path = require('path'), fs = require('fs'), cp = require('child_process');
const pptxgen = require('pptxgenjs'), React = require('react'), RDS = require('react-dom/server'), sharp = require('sharp');
const SKILL = process.env.PPTX_SKILL || '/mnt/skills/public/pptx';
const { applyTheme } = require(SKILL + '/scripts/apply_theme.js');

const THEME = { name: 'FIOS Ag Science', headFontFace: 'Calibri', bodyFontFace: 'Calibri', colors: {
  dk1: '14263F', lt1: 'FFFFFF', dk2: '173A24', lt2: 'EEF4E4', accent1: '4F7D1F', accent2: 'FFD166', accent3: '8A5A2B',
  accent4: 'B5441A', accent5: '1D6E8C', accent6: '9CC069', hlink: '1D6E8C', folHlink: '6A3FA0' } };
const W = 13.333, H = 7.5, M = 0.6;

function deck(o) {
  const p = new pptxgen(); p.layout = 'LAYOUT_WIDE'; p.theme = { headFontFace: 'Calibri', bodyFontFace: 'Calibri' };
  p.title = `Chapter ${o.n}: ${o.title}`; p.author = 'FIOS Learning'; p.company = 'FIOS Learning'; p.subject = 'Leaving Certificate Agricultural Science';
  const C = p.SchemeColor, S = p.ShapeType;
  const foot = (c) => [{ text: { text: `FIOS Learning  |  LC Ag Science  |  Chapter ${o.n}: ${o.title}`, options: { x: M, y: 7.02, w: 9, h: 0.3, fontSize: 11, color: c, margin: 0, isTextBox: true } } }];
  const ph = (name, type, x, y, w, h, extra) => ({ placeholder: { options: Object.assign({ name, type, x, y, w, h, margin: 0 }, extra), text: '' } });
  p.defineSlideMaster({ title: 'Cover', background: { color: C.text2 }, objects: [
    ph('title', 'title', 0.75, 2.2, 6.3, 2.3, { fontSize: 48, bold: true, color: C.background1, align: 'left', valign: 'top' }),
    ph('body', 'body', 0.75, 4.75, 6.0, 1.3, { fontSize: 22, color: C.background1, align: 'left', valign: 'top' })] });
  const std = (title, bg, tc, fc) => p.defineSlideMaster({ title, background: { color: bg }, slideNumber: { x: 12.2, y: 7.0, w: 0.55, h: 0.3, fontSize: 11, color: fc, align: 'right' }, objects: [
    ph('title', 'title', M, 0.72, 12.1, 0.75, { fontSize: 36, bold: true, color: tc, align: 'left', valign: 'middle' }), ...foot(fc)] });
  std('Content', C.background1, C.text2, C.text2);
  std('Activity', C.background2, C.text2, C.text2);
  std('Dark', C.text2, C.background1, C.background1);
  let sec = null;
  const d = { p, C, S, W, H, M, o, img: (f) => path.join(__dirname, 'img', String(o.n).padStart(2, '0'), f) };
  d.section = (t) => { sec = t; p.addSection({ title: t }); };
  /* kind: Content | Activity | Dark. tag = small label over the title, e.g. "Vote" */
  d.slide = (kind, title, tag, notes) => {
    const s = p.addSlide({ masterName: kind, sectionTitle: sec });
    s.addText(title, { placeholder: 'title' });
    if (tag) { const dark = kind === 'Dark', w = 0.36 + tag.length * 0.108;
      s.addText(tag, { shape: S.roundRect, rectRadius: 0.15, x: M, y: 0.33, w, h: 0.32, fontSize: 14, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: 'Tag',
        color: dark ? C.text2 : (kind === 'Activity' ? C.text1 : C.background1), fill: { color: dark || kind === 'Activity' ? C.accent2 : C.accent1 } }); }
    if (notes) s.addNotes(notes); return s;
  };
  d.text = (s, t, x, y, w, h, opt) => s.addText(t, Object.assign({ x, y, w, h, fontSize: 18, color: C.text1, margin: 0, valign: 'top', align: 'left', isTextBox: true }, opt));
  d.box = (s, x, y, w, h, fill, opt) => s.addShape(S.roundRect, Object.assign({ x, y, w, h, rectRadius: 0.12, fill: { color: fill || C.background2 } }, opt));
  /* Text margins given as a list are [left, right, bottom, top] in points (pptxgenjs order). */
  /* rounded label with text inside */
  d.pill = (s, t, x, y, w, h, fill, color, opt) => s.addText(t, Object.assign({ shape: S.roundRect, rectRadius: Math.min(0.14, h / 3), x, y, w, h, fill: { color: fill }, color, fontSize: 18, bold: true, align: 'center', valign: 'middle', margin: 0.06 }, opt));
  d.bullets = (s, items, x, y, w, h, opt) => s.addText(items.map((t, i) => ({ text: t, options: { bullet: { indent: 16 }, breakLine: i < items.length - 1 } })),
    Object.assign({ x, y, w, h, fontSize: 18, color: C.text1, margin: 0, valign: 'top', paraSpaceAfter: 8, isTextBox: true }, opt));
  /* icon in a coloured circle; lib+name from react-icons */
  d.icon = (s, name, x, y, size, fill, hex, opt) => { s.addShape(S.ellipse, Object.assign({ x, y, w: size, h: size, fill: { color: fill } }, opt)); return d.glyph(s, name, x + size * 0.2, y + size * 0.2, size * 0.6, hex, opt); };
  const cache = {};
  d.load = async (names) => { for (const n of names) { for (const hex of ['FFFFFF', '173A24']) {
      const lib = n.startsWith('Gi') ? 'gi' : 'fa'; const I = require('react-icons/' + lib)[n]; if (!I) throw new Error('no icon ' + n);
      const svg = RDS.renderToStaticMarkup(React.createElement(I, { color: '#' + hex, size: '256' }));
      cache[n + hex] = 'image/png;base64,' + (await sharp(Buffer.from(svg)).png().toBuffer()).toString('base64'); } } };
  d.glyph = (s, name, x, y, size, hex, opt) => s.addImage(Object.assign({ data: cache[name + (hex || 'FFFFFF')], x, y, w: size, h: size, altText: 'Icon' }, opt));
  /* photo cropped to fill a frame (crop done here so the file stays small) */
  d.photo = async (s, f, x, y, w, h, alt, credit, pos) => {
    const pw = Math.round(Math.min(1600, w * 130)), buf = await sharp(d.img(f)).resize(pw, Math.round(pw * h / w), { fit: 'cover', position: pos || 'centre' }).jpeg({ quality: 82 }).toBuffer();
    s.addImage({ data: 'image/jpeg;base64,' + buf.toString('base64'), x, y, w, h, altText: alt, objectName: 'Photo' });
    if (credit) s.addText('Photo: ' + credit, { x, y: y + h + 0.04, w, h: 0.22, fontSize: 10, color: C.text1, margin: 0, align: 'right', isTextBox: true });
  };
  /* Vote A to D: question, four options, click 1 rings the right one and shows why */
  d.vote = (title, q, opts, right, why, notes) => {
    const s = d.slide('Activity', title, 'Vote: A, B, C or D', notes);
    d.text(s, q, M, 1.65, 12.1, 0.95, { fontSize: 24, bold: true });
    const cols = [C.accent5, C.accent3, C.accent1, C.accent4];
    opts.forEach((t, i) => { const x = M + (i % 2) * 6.15, y = 2.75 + Math.floor(i / 2) * 1.35;
      d.box(s, x, y, 5.95, 1.15, C.background1); d.pill(s, 'ABCD'[i], x + 0.15, y + 0.18, 0.8, 0.8, cols[i], C.background1, { fontSize: 28 });
      d.text(s, t, x + 1.15, y + 0.08, 4.65, 1.0, { fontSize: 20, valign: 'middle' });
      if (i === right) s.addShape(S.roundRect, { x: x - 0.04, y: y - 0.04, w: 6.03, h: 1.23, rectRadius: 0.14, line: { color: C.accent1, width: 5 }, fill: { color: C.background1, transparency: 100 }, objectName: 'Reveal 1 ring' }); });
    s.addText([{ text: `Answer: ${'ABCD'[right]}. `, options: { bold: true, color: C.accent2 } }, { text: why }], { shape: S.roundRect, rectRadius: 0.12, x: M, y: 5.55, w: 12.1, h: 1.15, fill: { color: C.text2 }, color: C.background1, fontSize: 20, margin: [16, 16, 2, 2], valign: 'middle', objectName: 'Reveal 1 answer' });
    return s;
  };
  d.write = async (out) => { await p.writeFile({ fileName: out }); await applyTheme(out, THEME);
    cp.execFileSync('python3', [path.join(__dirname, 'animate.py'), out], { stdio: 'inherit' }); };
  return d;
}
module.exports = { deck, THEME, W, H, M };
