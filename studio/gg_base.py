"""What all Bad Idea Greg videos share: light, camera, places, captions, stills, renderer. A video does `from gg_base import *`, fills
CH (captions), HOT (yellow words), WIDE (wider lens per shot) and calls play(SHOTS, TOTAL). f(t, u since the cut, d length) draws a shot and returns cam(...)."""
import sys, cv2, subprocess, os
import gg_cast as C
from gg_cast import *
from engine import timeline, caption_chunks, recut, join_caption
WIDE, HOT, COL, CH, SHOTS, STARTS = {}, set(), {}, [], [], []     # COL: caption words with a color of their own
def play(shots, total): SHOTS[:] = shots; STARTS[:] = [a for a, _ in shots] + [total]; return STARTS
ROOM = dict(sun=(.5, .8, .75), sunc=(.55, .48, .38), ambs=(.66, .62, .60), ambg=(.44, .38, .36), low=rgb('F3E3CC'), high=rgb('E9CFAE'), fogd=0)
DARK = dict(sun=(-.45, .8, .35), sunc=(.26, .34, .60), ambs=(.20, .25, .46), ambg=(.12, .13, .26), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=.008)
FRONT = dict(sun=(.40, .75, .85))
def shk(t, t0, a=.05): return a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 55) if t >= t0 else 0
def handheld(t, a=.012): return a * math.sin(t * 1.9), a * math.sin(t * 2.7 + 1), 0
NOW = ['']
def cam(eye, to, fov=36, t=0, light=None, roll=0, reach=9, hh=1, **k):
    h = handheld(t); q = math.tan(math.radians(fov / 2)) * WIDE.get(NOW[0], 1.0); return K.shoot(np.array(eye) + np.array(h) * hh, to, 2 * math.degrees(math.atan(q)), light, reach, roll)
FEET = lambda ph, w=.20, up=.10: tuple((s * .11, max(0, math.cos(ph + (0 if s > 0 else math.pi))) * up, math.sin(ph + (0 if s > 0 else math.pi)) * w) for s in (1, -1))
def yard(night_=False, lit=0, seed=1, own=True):
    g = GRASS; lawn(g); put('box', T(0, .004, 7) @ S(90, .02, 4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .02, 7) @ S(1.4, .02, .14), WHITE) for i in range(16)]; put('box', T(0, .03, 4.7) @ S(90, .08, .7), rgb('D9D4C8'))
    house(T(-3.6, 0, -8), lit=0); house(T(5.2, 0, -8), rgb('BBD8F2'), rgb('4B5A7A'), RED, lit=lit); house(T(-13, 0, -8.5), rgb('F6B7B0'), rgb('7A5A8A')); house(T(14.5, 0, -8.5), rgb('CDE8B5'), rgb('A8553F'))
    fence(-5.4, 4.2, .95, along_z=True); tree(T(-7.4, 0, -3.4)); tree(T(2.4, 0, -4.6), .85, rgb('57B04A')); tree(T(8.6, 0, -3), 1.0, kind=1); tree(T(-1, 0, -15), 1.6, kind=1); tree(T(-9, 0, -16), 1.7); tree(T(9.5, 0, -16), 1.8, kind=1); bush(T(-5.2, 0, -5.0)); bush(T(-2, 0, -5.1), s=.8); bush(T(3.4, 0, -5.0)); bush(T(7, 0, -5.1), s=.9)
    put('box', T(-3.6, .012, -1.2) @ S(1.1, .03, 9), rgb('D9D4C8')); tufts(-7, .8, -4.5, 4, 90, g, seed); tufts(1.2, 8, -4.5, 4, 60, g, 5)
    if night_: put('ball2', T(5, 17, -40) @ S(2.6), rgb('FFF6D0'), 1.0); [put('rock', T(x, y, -45) @ S(.10), (1, 1, 1), 1.0) for x, y in ((-14, 14), (-9, 20), (-4, 16), (0, 22), (10, 24), (13, 13), (-12, 25), (-6, 27), (3, 28))]
    else: cloud(-6, 11, -34, 1.1); cloud(7, 14, -38, 1.4); cloud(0, 20, -42, 1.0)
def room(wall=rgb('F4C98B'), floor_=rgb('B9794A'), z=-3.0, trim=WHITE, w=9):
    put('box', T(0, -.05, 0) @ S(30, .1, 30), floor_); [put('box', T(x * .9, .002, 0) @ S(.02, .01, 30), mix(floor_, INK, .15)) for x in range(-6, 7)]; put('box', T(0, 2.6, z) @ S(w * 2, 5.4, .1), wall); put('box', T(0, .10, z + .08) @ S(w * 2, .2, .06), trim)
def court():
    room(rgb('E8DCC4'), rgb('8E5A3A'), -3.2); [put('cyl20', T(x, 2.4, -2.9) @ S(.26, 5, .26), WHITE) for x in (-2.6, 2.6)]; put('box', T(0, 1.0, -3.12) @ S(18, 2.0, .1), rgb('7A4A2C')); [put('soft', T(x, 1.0, -3.04) @ S(.8, 1.6, .06), rgb('8E5A3A')) for x in np.arange(-4, 4.1, 1.0)]
def frame_(key, draw, x, y, z, w, h): put('soft', T(x, y, z) @ S(w + .12, h + .12, .06), GOLD); K.pic(('fr', key), draw, T(x, y, z + .034) @ S(w, h, 1), 512, int(512 * h / w))
def mallet(M): put('cyl', M @ T(0, .22, 0) @ S(.022, .50, .022), WOOD); put('cyl', M @ T(0, .46, 0) @ RX(math.pi / 2) @ S(.075, .22, .075), WOOD_D)
def armchair(M, col): put('soft', M @ T(0, .28, 0) @ S(1.1, .36, .95), col); put('soft', M @ T(0, .80, -.40) @ S(1.1, 1.15, .28), mix(col, INK, .08)); [put('soft', M @ T(s * .56, .48, .02) @ S(.24, .52, .92), mix(col, WHITE, .08)) for s in (1, -1)]
def table(M): put('soft', M @ T(0, .74, 0) @ S(1.7, .07, .7), WOOD); [put('box', M @ T(x, .36, 0) @ S(.07, .72, .5), WOOD_D) for x in (-.7, .7)]
def captions(a, t):
    c = next((q for q in CH if q['t0'] <= t < q['t1']), None)
    if not c: return a
    h, y0, size = 300, 1210, 104; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, h); x = cairo.Context(s); x.select_font_face(FONT); words = [w[0] for w in c['words']]; full = ' '.join(words); x.set_font_size(size); lines = [words]
    if x.text_extents(full)[2] > 900 and len(words) > 1: m = min(range(1, len(words)), key=lambda i: abs(len(' '.join(words[:i])) - len(' '.join(words[i:])))); lines = [words[:m], words[m:]]
    ww = max(x.text_extents(' '.join(l))[2] for l in lines); k = min(1, 940 / ww) * (.82 + .18 * back(ramp(t, c['t0'], c['t0'] + .10))); x.translate(W / 2, h / 2); x.scale(k, k); n = 0; x.set_line_join(cairo.LINE_JOIN_ROUND)
    for j, l in enumerate(lines):
        x.set_font_size(size); px = -x.text_extents(' '.join(l))[4] / 2; py = (j - (len(lines) - 1) / 2) * 112 + 36
        for w in l: x.move_to(px, py); x.text_path(w); x.set_source_rgb(*INK); x.set_line_width(24); x.stroke(); px += x.text_extents(w + ' ')[4]
        px = -x.text_extents(' '.join(l))[4] / 2
        for w in l: x.move_to(px, py); x.set_source_rgb(*(COL.get(w) or (rgb('FFD23F') if w in HOT else (1, 1, 1)))); x.show_text(w); px += x.text_extents(w + ' ')[4]
    s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(h, W, 4); al = cv2.cvtColor(255 - q[:, :, 3], cv2.COLOR_GRAY2RGB); a = a.copy(); a[y0:y0 + h] = cv2.add(cv2.multiply(a[y0:y0 + h], al, scale=1 / 255), cv2.cvtColor(q, cv2.COLOR_BGRA2RGB)); return a
def frame(t):
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); K.clear(); NOW[0] = getattr(SHOTS[i][1], '__name__', '').replace('<lambda>', 's_doghouse'); return captions(SHOTS[i][1](t, t - STARTS[i], STARTS[i + 1] - STARTS[i]), t)
def sheet(ts, path, cols=9, s=.24): I = [cv2.putText(cv2.resize(frame(t), None, fx=s, fy=s, interpolation=cv2.INTER_AREA), f'{t:.2f}', (6, 22), 0, .6, (255, 255, 0), 2) for t in ts]; I += [np.zeros_like(I[0])] * (-len(I) % cols); cv2.imwrite(path, cv2.cvtColor(np.vstack([np.hstack(I[j:j + cols]) for j in range(0, len(I), cols)]), cv2.COLOR_RGB2BGR), [1, 88])
def render(path, a, b):
    tmp = path.replace('.mp4', '.part.mp4'); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000', tmp], stdin=subprocess.PIPE)
    for n in range(round(a * 30), round(b * 30)): p.stdin.write(np.ascontiguousarray(frame(n / 30)).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)
def main(name):
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'; D = [round(b - a, 2) for a, b in zip(STARTS, STARTS[1:])]; print('length', round(STARTS[-1], 2), len(SHOTS), 'shots; longest', max(D), 'shortest', min(D))
    if len(name) > 2 and name.startswith('gg') and STARTS[-1] > 45: print(f'TOO LONG: {STARTS[-1]:.1f} s, a Short may have 45 at most (GUIDE.md, "Three rules"). Only Evan\'s own scripts may be longer.')
    if m == 'open': sheet([0, .2, .5, 1.0], f'/tmp/s/{name}-open.jpg', 4, .34)
    elif m == 'sheet': sheet([a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])], f'/tmp/s/{name}.jpg')
    elif m == 'at': sheet([float(x) for x in sys.argv[3:]], sys.argv[2], 7, .30)
    elif m == 'shot': n = sys.argv[3].split(','); sheet([STARTS[i] + (STARTS[i + 1] - STARTS[i]) * float(k) for i in range(len(SHOTS)) if SHOTS[i][1].__name__ in n for k in (sys.argv[4] if len(sys.argv) > 4 else '.1,.5,.95').split(',')], sys.argv[2], 6, .34)
    elif m == 'names': [print(f'{a:6.2f} {d:5.2f} {f.__name__}') for (a, f), d in zip(SHOTS, D)]
    elif m == 'render': render(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
