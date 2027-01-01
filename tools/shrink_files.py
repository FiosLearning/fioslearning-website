"""Makes the site's PDFs and PowerPoints smaller without changing how they look. GitHub Pages allows 1 GB in total.
   pip install pikepdf pymupdf pyoxipng imagequant pillow numpy
   python3 tools/shrink_files.py [folder or file ...]      (no argument: every PDF, PowerPoint and zip on the site)
PDFs are only packed tighter: pictures, fonts and text are not touched, and every page is compared with the original.
PowerPoint PNGs get a 256-colour palette only when the change can't be seen; otherwise they are packed tighter.
A file is replaced only if it passes the checks and gets at least 5% smaller, so running this twice is safe.
add_ty_set.py and add_ty_missions.py run it on what they add."""
import io, json, os, subprocess, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
import imagequant, numpy as np, oxipng, pikepdf, pymupdf
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DPI = 50
Image.MAX_IMAGE_PIXELS = None

def small_pdf(a):
    pikepdf.settings.set_flate_compression_level(9)
    with pikepdf.open(io.BytesIO(a)) as d:
        if d.is_encrypted or "/Perms" in d.Root or "/SigFlags" in d.Root.get("/AcroForm", {}): return a
        b = io.BytesIO()
        d.save(b, object_stream_mode=pikepdf.ObjectStreamMode.generate, recompress_flate=True,
               stream_decode_level=pikepdf.StreamDecodeLevel.generalized, deterministic_id=True)
    b = b.getvalue()
    if not worth(a, b): return a
    A, B = pymupdf.open("pdf", a), pymupdf.open("pdf", b)
    if len(A) != len(B) or A.get_toc() != B.get_toc() or A.metadata["title"] != B.metadata["title"]: raise ValueError("pages or outline differ")
    for p, q in zip(A, B):
        if p.rect != q.rect or p.get_text() != q.get_text() or len(p.get_links()) != len(q.get_links()) \
           or len(list(p.widgets())) != len(list(q.widgets())) or p.get_pixmap(dpi=DPI).samples != q.get_pixmap(dpi=DPI).samples:
            raise ValueError("page %d differs" % (p.number + 1))
    return b

def same_look(im, q):
    """True if the palette version can't be told apart, on a white slide and on a dark one."""
    for bg in ("white", (11, 22, 51)):
        A, B = (np.asarray(Image.alpha_composite(Image.new("RGBA", im.size, bg), x).convert("RGB"), np.int16) for x in (im, q))
        d = np.abs(A - B)
        if (d.astype(np.int32) ** 2).mean() > 0.65 or (d.max(2) > 12).mean() > 0.001: return False  # 50 dB, 0.1% of pixels
    return True

def small_png(a):
    best = oxipng.optimize_from_memory(a, level=2, strip=oxipng.StripChunks.safe())
    im = Image.open(io.BytesIO(a))
    if getattr(im, "n_frames", 1) == 1 and im.mode in ("RGB", "RGBA", "P", "L", "LA") and "icc_profile" not in im.info:
        rgba = im.convert("RGBA"); q = imagequant.quantize_pil_image(rgba, dithering_level=1.0, max_colors=256, min_quality=0, max_quality=100)
        if same_look(rgba, q.convert("RGBA")):
            b = io.BytesIO(); q.save(b, "PNG", **({"dpi": im.info["dpi"]} if "dpi" in im.info else {}))
            b = oxipng.optimize_from_memory(b.getvalue(), level=2)
            if len(b) < len(best): best = b
    return best if len(best) < len(a) else a

def repack(a, change):
    """Rewrites a zip with the same members in the same order; change(name, data) returns the new data."""
    Z, b = zipfile.ZipFile(io.BytesIO(a)), io.BytesIO()
    with zipfile.ZipFile(b, "w") as W:
        for i in Z.infolist():
            x = change(i.filename, Z.read(i)); n = zipfile.ZipInfo(i.filename, i.date_time)
            n.external_attr = i.external_attr; n.compress_type = i.compress_type
            W.writestr(n, x, compresslevel=9)
    b = b.getvalue(); Y = zipfile.ZipFile(io.BytesIO(b))
    if Y.testzip() or Y.namelist() != Z.namelist(): raise ValueError("zip contents differ")
    return b if worth(a, b) else a

def small_pptx(a): return repack(a, lambda n, x: small_png(x) if n.lower().endswith(".png") else x)
def small_zip(a): return repack(a, lambda n, x: SMALL[n[n.rfind("."):].lower()](x) if n[n.rfind("."):].lower() in SMALL else x)
def worth(a, b): return len(b) < len(a) * 0.95
SMALL = {".pdf": small_pdf, ".pptx": small_pptx}

def one(p):
    a = open(p, "rb").read(); f = {**SMALL, ".zip": small_zip}[os.path.splitext(p)[1].lower()]
    try: b = f(a)
    except Exception as e: return p, len(a), len(a), "%s: %s" % (type(e).__name__, e)
    if b is not a:
        with open(p + ".tmp", "wb") as h: h.write(b)
        os.replace(p + ".tmp", p)
    return p, len(a), len(b), None

def main(where):
    fs = []
    for w in where or [ROOT]:
        for d, ds, n in os.walk(w) if os.path.isdir(w) else [(os.path.dirname(w), [], [os.path.basename(w)])]:
            ds[:] = [x for x in ds if x != ".git"]
            fs += [os.path.abspath(os.path.join(d, x)) for x in n if x.lower().endswith((".pdf", ".pptx", ".zip"))]
    fs.sort(key=os.path.getsize, reverse=True)
    with ProcessPoolExecutor() as e: r = list(e.map(one, fs, chunksize=4))
    mp = os.path.join(ROOT, "files-meta.json"); FM = json.load(open(mp))
    for p, a, b, _ in r:
        k = os.path.relpath(p, ROOT).replace(os.sep, "/")
        if k in FM and abs(FM[k][1] - b / 1024) > 1: FM[k][1] = max(1, round(b / 1024))
    json.dump(FM, open(mp, "w"), separators=(",", ":"))
    for p, _, _, err in r:
        if err: print("left as it was:", os.path.relpath(p, ROOT), err)
    print("%d files, %d made smaller: %.1f MB -> %.1f MB" % (len(r), sum(b < a for _, a, b, _ in r), sum(x[1] for x in r) / 1e6, sum(x[2] for x in r) / 1e6))

if __name__ == "__main__": main(sys.argv[1:])
