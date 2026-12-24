"""python3 cover.py L1 [step]: finds places a shot does not paint (they would show the frame before). Draws each moment over black and over white and compares."""
import sys, importlib
ep = sys.argv[1]; W_ = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [.02, .3, .65, .98]; only = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None; sys.argv = ['x']
E = importlib.import_module(ep); import engine, numpy as np
s, c = engine.surface(); bad = 0
def shot(t, v): c.save(); c.identity_matrix(); c.set_source_rgb(v, v, v); c.paint(); c.restore(); c.save(); E.draw(c, t); c.restore(); s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(engine.H, -1, 4)[:, :engine.W, :3].astype(np.int16).copy()
for i, (a, b) in enumerate(zip(E.STARTS, E.STARTS[1:])):
    if only and i not in only: continue
    for w in W_:
        t = a + (b - a) * w; q = np.abs(shot(t, 0) - shot(t, 1)).max(2) > 3; n = int(q.sum())
        if n > 200: y, x = np.nonzero(q); bad += 1; print(f'shot {i} {E.SHOTS[i][1].__name__} at {t:.2f}: {n} pixels open, x {x.min()}-{x.max()}, y {y.min()}-{y.max()}', flush=True)
print('done,', bad, 'open frames')
