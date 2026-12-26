"""python3 crash.py L3 [every]: draws every frame of a film very small (a tenth of the size, two at a time, about four minutes for nine minutes of film), only to find frames that crash.
A pop that starts at size 0 is enough for "invalid matrix": on L3 three shots had one frame like that, and each would have stopped the drawing after minutes. Run it before finish_long.py. every: only each n-th frame."""
import sys, os, importlib, subprocess, time, traceback
ep, every, part = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1, int(sys.argv[3]) if len(sys.argv) > 3 else None; os.chdir(os.path.dirname(os.path.abspath(__file__)))
if part is None:
    q = [subprocess.Popen([sys.executable, 'crash.py', ep, str(every), str(i)]) for i in (0, 1)]; sys.exit(max(p.wait() for p in q))
sys.argv = ['x']; E = importlib.import_module(ep); import engine, cairocffi as cairo
bad, t0, k = {}, time.time(), .1; s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(engine.W * k), int(engine.H * k))
for i in range(part * every, int(E.TOTAL * 30), 2 * every):
    c = cairo.Context(s); c.scale(k, k); t = i / 30
    try: E.draw(c, t)
    except Exception as e:
        j = max(j for j in range(len(E.SHOTS)) if E.STARTS[j] <= t + 1e-6); nm = E.SHOTS[j][1].__name__; bad[nm] = bad.get(nm, 0) + 1
        if bad[nm] == 1: print(f'{t:.3f} {nm}, {t - E.STARTS[j]:.3f} s into the shot: {type(e).__name__} {str(e)[:80]}, at', [(os.path.basename(q.filename), q.lineno) for q in traceback.extract_tb(e.__traceback__) if 'studio' in q.filename][-3:], flush=True)
print(f'half {part + 1}: {len(bad)} shots with frames that crash', bad or '', f'({time.time() - t0:.0f} s)'); sys.exit(bool(bad))
