"""python3 every.py ep04 out.jpg start end step [cols] [scale]: a frame every few tenths of a second, to check motion."""
import sys, importlib
ep, out, a, b, st = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]); cols = int(sys.argv[6]) if len(sys.argv) > 6 else 10; sc = float(sys.argv[7]) if len(sys.argv) > 7 else .17; sys.argv = ['x']
E = importlib.import_module(ep); from engine import stills
n = int(round((b - a) / st)); stills(E.draw, [a + i * st for i in range(n) if a + i * st < E.TOTAL], out, cols, sc)
