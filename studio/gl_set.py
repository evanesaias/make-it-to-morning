"""Furniture and small helpers from gl03_base.py (GL03) without its timeline, for any long video: from gl_set import *"""
from gl_kit import *
STEEL = rgb('B8C2D2')
def sofa_(M, col=rgb('4F9B8A')): put('soft', M @ T(0, .27, 0) @ S(2.1, .34, .85), col); put('soft', M @ T(0, .68, -.34) @ S(2.1, .78, .24), mix(col, INK, .08)); [put('soft', M @ T(s * 1.02, .42, .02) @ S(.22, .50, .88), mix(col, WHITE, .10)) for s in (1, -1)]; [put('soft', M @ T(s * .46, .46, .05) @ S(.88, .12, .72), mix(col, WHITE, .05)) for s in (1, -1)]
def flamp(M, lit=1): put('cyl20', M @ T(0, .02, 0) @ S(.18, .04, .18), INK); put('cyl', M @ T(0, .75, 0) @ S(.02, 1.5, .02), GOLD); put('bell', M @ T(0, 1.55, 0) @ S(.26, .34, .26), rgb('FFE6A8'), .75 if lit else .1)
def telly(M): put('soft', M @ T(0, .25, 0) @ S(1.3, .5, .4), WOOD_D); put('soft', M @ T(0, .88, 0) @ S(1.2, .72, .08), INK); put('box', M @ T(0, .88, .045) @ S(1.1, .62, .01), rgb('4A6A9A'), .4)
def toastr(M): put('soft', M @ T(0, .10, 0) @ S(.32, .20, .20), STEEL); [put('box', M @ T(0, .20, z) @ S(.24, .012, .035), INK) for z in (-.045, .045)]; put('soft', M @ T(.17, .12, 0) @ S(.03, .03, .05), INK)
def label(M, a, b, s=1.0): K.pic(('lab', a, b), lambda c: (ctext(c, a, 400, 120, 140, rgb('FFD23F'), stroke=30), ctext(c, b, 400, 215, 72, WHITE, stroke=22)), M @ S(1.4 * s, .42 * s, 1), 800, 240, 1.0)
def counter(x0, x1, z, col, top=WOOD_D): n = round((x1 - x0) / .9); [put('soft', T(x0 + .45 + .9 * i, .44, z) @ S(.88, .88, .62), col) for i in range(n)]; [put('soft', T(x0 + .45 + .9 * i, .70, z + .32) @ S(.25, .03, .03), METAL) for i in range(n)]; put('soft', T((x0 + x1) / 2, .91, z) @ S(x1 - x0 + .1, .06, .70), top)
def stove(x, z): put('soft', T(x, .46, z) @ S(.80, .93, .66), rgb('EDEFF4')); put('box', T(x, .945, z) @ S(.78, .02, .62), INK); put('soft', T(x, .45, z + .34) @ S(.58, .42, .02), rgb('3A4050')); [put('cyl', T(x - .27 + .18 * i, .80, z + .34) @ RX(math.pi / 2) @ S(.035, .04, .035), INK) for i in range(4)]
def windowf(x, y, z, w, h, sky=rgb('8FD0F0'), e=.7): put('box', T(x, y, z) @ S(w + .14, h + .14, .05), WHITE); put('box', T(x, y, z + .03) @ S(w, h, .02), sky, e); put('box', T(x, y, z + .045) @ S(.04, h, .02), WHITE); put('box', T(x, y, z + .045) @ S(w, .04, .02), WHITE)
def winwall(col, y0=.95, y1=2.15, w=1.7, night=0):
    """An outside wall in the plane z = 0 with a real hole in it: look through it to z < 0."""
    put('box', T(0, y0 / 2 - .3, 0) @ S(14, y0 + .6, .16), col); put('box', T(0, (y1 + 5) / 2, 0) @ S(14, 5 - y1, .16), col); [put('box', T(s * (w / 2 + 3.5), (y0 + y1) / 2, 0) @ S(7, y1 - y0, .16), col) for s in (1, -1)]; [put('box', T(0, .3 + .32 * i, .085) @ S(14, .02, .02), mix(col, INK, .12)) for i in range(12) if not y0 - .1 < .3 + .32 * i < y1 + .1]
    [put('box', T(s * w / 2, (y0 + y1) / 2, .06) @ S(.10, y1 - y0 + .1, .16), WHITE) for s in (1, -1)]; put('box', T(0, y1, .06) @ S(w + .2, .10, .16), WHITE); put('box', T(0, y0 - .02, .12) @ S(w + .3, .08, .28), WHITE)
def lay(p, up, fwd, piv=.95):
    """Puts a standing figure anywhere: up is where the head points, fwd where the belly looks, piv the height that lands on p."""
    u = np.array(up, float); u /= np.linalg.norm(u); f = np.array(fwd, float); f -= u * f.dot(u); f /= np.linalg.norm(f); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = np.cross(u, f), u, f, p; return m @ T(0, -piv, 0)
def zzz(M, t): [K.pic('zz', lambda c: ctext(c, 'Z', 64, 100, 110, WHITE, stroke=14), M @ T(.22 * q + .05 * math.sin(t * 3 + i), .62 * q, 0) @ S(.12 + .16 * q), 128, 128, 1.0) for i in range(3) for q in (((t * .45 + i / 3) % 1),)]
def seat_(f, M, t, y=.48, **k): """Somebody on a seat whose top is at y."""; return f(M, t, **{**dict(hip=y + .10, feet=((.13, 0, .42), (-.13, 0, .42)), hands=((.20, y + .20, .34), (-.20, y + .20, .34))), **k})
