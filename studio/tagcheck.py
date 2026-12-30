"""Where a source tag (longform.fact_tag) lies under a caption in a long video. python3 tagcheck.py L11
Goes through every shot that shows a tag, twice a second, and prints the ones a caption runs over. In 16:9 a tag at y 876 or higher is safe (new with L11)."""
import importlib, inspect, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); ep = sys.argv[1]; sys.argv = ['x']; E = importlib.import_module(ep); import engine, cairocffi as cairo
seen, rec = {}, []
def note(c, t, t0, t1, src, x=54, y=872): rec.append((src, x, y, x + engine.tw(src, 30) + 118)) if t0 <= t < t1 else None
for m in [q for n, q in list(sys.modules.items()) if n.startswith(ep) or n == '__main__']: m.fact_tag = note if hasattr(m, 'fact_tag') else getattr(m, 'fact_tag', note)
E.fact_tag = note; c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080)); size = engine.CAP_SIZE; n = 0
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]):
    if 'fact_tag' not in inspect.getsource(f): continue
    t = a + .02; n += 1
    while t < b:
        rec.clear(); c.save(); f(c, t, t - a, b - a); c.restore(); q = next((q for q in E.CH if q['t0'] <= t < q['t1']), None)
        for src, x0, y, x1 in rec:
            if q:
                s = ' '.join(w[0] for w in q['words']); w = engine.tw(s, size) / 2; k = (f.__name__, s)
                if min(x1, 960 + w + 8) > max(x0, 952 - w) and y + 32 > engine.CAP_Y - size + 4 and k not in seen: seen[k] = 1; print(f'{t:7.2f} {f.__name__:12s} "{src}" at y {y} under "{s}"', flush=True)
        t += .5
print(f'{n} shots with a tag looked at, {len(seen)} captions over one')
