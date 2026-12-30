"""python3 cues.py gl02 gl02_a gl02_b: checks every cut('line', 'word', n) and A('line', 'word', n) in these files against the timed words, all at once."""
import sys, re, json
ep = sys.argv[1]; R = {r['key']: r['words'] for r in json.load(open(f'audio/{ep}/lines.json'))}; c = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
for f in sys.argv[2:]:
    for i, l in enumerate(open(f + '.py'), 1):
        for m in re.finditer(r"""(?:cut|A)\('(\w+)'(?:, (?:'([^']*)'|"([^"]*)"))?(?:, (\d+))?""", l):
            k, w, n = m[1], m[2] or m[3], int(m[4] or 1)
            if k not in R: print(f, i, 'no line', k)
            elif w and sum(c(q[0]) == c(w) for q in R[k]) < n: print(f, i, k, w, n, '|', ' '.join(q[0] for q in R[k]))
