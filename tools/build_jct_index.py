#!/usr/bin/env python3
"""Builds jc-themes/lessons.json, a small list of every JC Science by Theme lesson and its files,
so the Resource Finder (find/) can search and filter them like the other subjects.

It reads the unit pages that jc-themes/_build/build.py has already made, so it needs nothing else.
Run it from the repository root after rebuilding JC Science by Theme:  python3 tools/build_jct_index.py
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JT = os.path.join(ROOT, "jc-themes")
TAG = re.compile(r"<[^>]+>")


def text(s):
    return html.unescape(TAG.sub("", s)).strip()


def main():
    units = []
    for d in sorted(x for x in os.listdir(JT) if re.fullmatch(r"unit-\d\d", x)):
        s = open(os.path.join(JT, d, "index.html"), encoding="utf-8").read()
        n = int(d[-2:])
        title = text(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))
        lessons = []
        for m in re.finditer(r'<details class="lc" id="lesson-(\d+)">(.*?)</details>', s, re.S):
            body = m.group(2)
            files = [
                {"k": text(k), "p": "jc-themes/" + p.replace("../", "", 1), "f": text(f)}
                for p, k, f in re.findall(r'<a class="file" href="([^"]+)"[^>]*>.*?<b>(.*?)</b><span>(.*?)</span>', body, re.S)
            ]
            kw = re.search(r'<div class="kv"><b>Key words</b><p>(.*?)</p>', body, re.S)
            lessons.append({
                "n": int(m.group(1)),
                "t": text(re.search(r'<span class="wk">.*?</span><b>(.*?)</b>', body, re.S).group(1)),
                "li": text(re.search(r'<span class="li">(.*?)</span>', body, re.S).group(1)),
                "kw": text(kw.group(1)) if kw else "",
                "files": files,
            })
        slides = "jc-themes/slides/%s-slides.pptx" % d
        units.append({
            "n": n, "t": title, "dir": d, "lessons": lessons,
            "slides": slides if os.path.exists(os.path.join(ROOT, slides)) else "",
        })
    out = os.path.join(JT, "lessons.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"units": units}, f, ensure_ascii=False, separators=(",", ":"))
    print("%d units, %d lessons written to %s" % (len(units), sum(len(u["lessons"]) for u in units), os.path.relpath(out, ROOT)))


if __name__ == "__main__":
    main()
