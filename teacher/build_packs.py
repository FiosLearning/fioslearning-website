"""Builds teacher/packs.json from the Physics site data.
Run from the repository root after the Physics data changes:  python3 teacher/build_packs.py"""
import json, re, collections
m = json.load(open('physics/manifest.json'))
pr = json.load(open('physics/practice.json'))
ex = json.load(open('physics/exps.json'))
quiz = json.load(open('physics/quiz.json'))
files = collections.defaultdict(list)
for f in m['files']:
    files[f['g']].append({'s': f['s'], 't': f['t'], 'p': '../physics/' + f['p']})
docs = collections.defaultdict(dict)
for d in pr['docs']:
    docs[d['c']][d['k']] = d['items']
exps = collections.defaultdict(list)
for e in ex:
    ch, so = [x.strip() for x in e['ref'].split('|')]
    p = [int(x) for x in re.findall(r'\d+', ch)]
    for c in range(p[0], p[-1] + 1):
        exps[c].append({'n': e['n'], 't': e['title'], 'spec': so.replace('Specification outcome ', '')})
num = collections.Counter(x['c'] for x in pr['num'])
qc = collections.Counter(x['c'] for x in quiz)
packs = []
for c in m['chapters']:
    n = c['n']; D = docs[n]
    def cnt(k):
        it = D.get(k, []); return [sum(1 for x in it if x.get('a')), len(it)]
    packs.append({
        'n': n, 'title': c['title'], 'secs': c.get('secs', []),
        'answers': {'worksheet': cnt('ws'), 'test': cnt('test'), 'exam': cnt('exam')},
        'hl': sum(1 for k in ('ws', 'test', 'exam') for x in D.get(k, []) if x.get('hl')),
        'numerical': num[n], 'quiz': qc[n], 'exps': exps[n],
        'files': files['ch%02d' % n]})
course = files['course']
json.dump({'subject': 'Leaving Cert Physics', 'site': '../physics/', 'packs': packs, 'course': course},
          open('teacher/packs.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(packs), 'packs written')
