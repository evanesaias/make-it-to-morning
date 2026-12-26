"""python3 ends.py L3 out.jpg [from] [to]: the first and the last moment of every shot (.1 s after the cut and .05 s before the next one). Stills from the middle never show what goes wrong there:
a clock that already spins to the next scene, a label for the wrong day, a face that changes colour three frames too early. About 32 shots fit on one sheet that can still be read."""
import sys, os, importlib
ep, out = sys.argv[1], os.path.abspath(sys.argv[2]); a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else a + 32; sys.argv = ['x']; os.chdir(os.path.dirname(os.path.abspath(__file__)))
E = importlib.import_module(ep); from engine import stills
stills(E.draw, [q for i in range(a, min(b, len(E.SHOTS))) for q in (E.STARTS[i] + .10, E.STARTS[i + 1] - .05)], out, 8, .21)
