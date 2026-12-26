"""Frame loop, captions, night clock, choice cards and snow for every episode.
Shorts are 1080x1920. A long video starts with `import widescreen`, before anything else from the kit, and everything here becomes 1920x1080."""
import json, math, os, random, subprocess, sys
import numpy as np, cv2
import cairocffi as cairo
from rig import *

WIDE = os.environ.get('MITM_FORMAT') == 'wide'
W, H, FPS = (1920, 1080, 30) if WIDE else (1080, 1920, 30)
CX = W / 2

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def out_back(t, k=1.6): t = clamp(t) - 1; return t * t * ((k + 1) * t + k) + 1
def out_cubic(t): return 1 - (1 - clamp(t)) ** 3
def lerp(a, b, t): return a + (b - a) * t
def ramp(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def noise(t, s=0): return math.sin(t * 7.3 + s) * 0.5 + math.sin(t * 13.7 + s * 2.1) * 0.3 + math.sin(t * 23.1 + s * 3.7) * 0.2

def surface(w=W, h=H, alpha=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32 if alpha else cairo.FORMAT_RGB24, int(w), int(h)); return s, cairo.Context(s)

def vgrad(c, stops, y0=0, y1=H, w=W, h=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, col in stops: g.add_color_stop_rgb(p, *(rgb(col) if isinstance(col, str) else col))
    c.set_source(g); c.rectangle(0, 0, w, h); c.fill()

def blit(c, s, x=0, y=0, a=1.0):
    c.set_source_surface(s, x, y); c.get_source().set_filter(cairo.FILTER_BILINEAR)
    c.paint() if a >= 0.999 else c.paint_with_alpha(a)

class Cam:
    """with Cam(c, zoom, x, y, rot): draw in world space, zoomed about (x, y)."""
    def __init__(s, c, z=1.0, x=CX, y=H / 2, dx=0, dy=0, rot=0): s.c, s.z, s.x, s.y, s.dx, s.dy, s.rot = c, z, x, y, dx, dy, rot
    def __enter__(s):
        s.c.save(); s.c.translate(s.x + s.dx, s.y + s.dy); s.c.rotate(s.rot); s.c.scale(s.z, s.z); s.c.translate(-s.x, -s.y); return s.c
    def __exit__(s, *a): s.c.restore()

# ---------- snow: tiling sheets, one paint per layer ----------
class Snow:
    def __init__(s):
        s.sheets = []
        for seed, n, r0, r1, streak, al in ((1, 420, 1.2, 2.6, 5, .75), (2, 190, 2.6, 4.8, 14, .85), (3, 46, 7, 13, 40, .5)):
            R = random.Random(seed); S = 1200
            sf, c = surface(S, S, True); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for _ in range(n):
                x, y, r = R.uniform(0, S), R.uniform(0, S), R.uniform(r0, r1)
                c.set_source_rgba(0.93, 0.96, 1, al * R.uniform(.55, 1)); c.set_line_width(r * 2)
                for ox in (-S, 0, S):
                    for oy in (-S, 0, S):
                        c.move_to(x + ox, y + oy); c.line_to(x + ox - streak, y + oy + streak * .55); c.stroke()
            p = cairo.SurfacePattern(sf); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); s.sheets.append(p)
    def draw(s, c, t, wind=1.0, fall=1.0, a=1.0, layers=(0, 1, 2), scale=1.0):
        for i in layers:
            v = (260, 520, 1150)[i]
            P = 1200 * scale; c.save(); c.translate(-((t * v * wind) % P), (t * v * .62 * fall) % P); c.scale(scale, scale)
            c.set_source(s.sheets[i]); c.paint_with_alpha(a); c.restore()
SNOW = None
def snow(*a, **k):
    global SNOW
    SNOW = SNOW or Snow(); SNOW.draw(*a, **k)

_vig = {}
def vignette(c, a=0.55, col=(0.02, 0.02, 0.08)):
    key = (round(a, 2), col)
    if key not in _vig:
        s, x = surface(alpha=True)
        if WIDE: x.translate(CX, H * .5); x.scale(W / H, 1); g = cairo.RadialGradient(0, 0, H * .36, 0, 0, H * .74)
        else: g = cairo.RadialGradient(CX, H * .47, H * .28, CX, H * .47, H * .66)
        g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, a); x.set_source(g); x.paint(); _vig[key] = s
    c.set_source_surface(_vig[key]); c.paint()

def wash(c, col, a):
    if a > 0.002: c.set_source_rgba(*col, a); c.paint()

def sticker(c, box, draw, rim=(0.85, 0.9, 1.0), w=5, a=1.0):
    """Draw with a light outline so dark line art reads on a night background."""
    x0, y0, x1, y1 = box
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); c.push_group()
    r = draw(c)
    g = c.pop_group(); c.set_source_rgba(*rim, a)
    for i in range(10):
        an = 2 * math.pi * i / 10; c.save(); c.translate(math.cos(an) * w, math.sin(an) * w); c.mask(g); c.restore()
    c.set_source(g); c.paint(); c.restore(); return r

# ---------- timeline ----------
class Line:
    pass
def timeline(ep, plan, t0=0.08):
    """plan: list of (key, gap before, hold after)."""
    rows = {r['key']: r for r in json.load(open(f'audio/{ep}/lines.json'))}; L = {}; t = t0
    for key, gap, hold in plan:
        r = rows[key]; o = Line(); o.key = key; o.who = r['who']; o.t0 = t + gap; o.t1 = o.t0 + r['dur']; o.hold = hold
        o.words = [(w, o.t0 + a, o.t0 + b) for w, a, b in r['words']]; o.wav = f'audio/{ep}/{key}.wav'; L[key] = o; t = o.t1 + hold
        o.at = (lambda o: lambda i: o.words[i][1])(o)
    return L, t

# ---------- captions ----------
SAY = {'narrator': SUN, 'dispatcher': rgb('6FE7D8'), 'driver': rgb('9CC8FF'), 'speaker': rgb('8DF59A'), 'mechanic': rgb('9CC8FF'), 'captain': rgb('9CC8FF'), 'tag': rgb('FF8A7A'), 'book': rgb('CDB8FF'), 'ruth': rgb('CDB8FF')}
CAP_SIZE, CAP_MAX, CAP_Y = (60, 1220, 978) if WIDE else (92, 800, 1330)
_m, _mc = surface(8, 8);
def tw(s, size=CAP_SIZE):
    _mc.select_font_face('Lilita One'); _mc.set_font_size(size); return _mc.text_extents(s)[4]

def caption_chunks(L, big=()):
    out = []
    if WIDE: return wide_chunks(L)
    for o in L.values():
        cur = []; quote = o.who != 'narrator'
        def flush():
            nonlocal cur
            if cur: out.append(dict(words=cur, who=o.who, key=o.key)); cur = []
        for i, (w, a, b) in enumerate(o.words):
            cur.append((w.upper(), a, b))
            line = ' '.join(x[0] for x in cur); nxt = o.words[i + 1][0].upper() if i + 1 < len(o.words) else ''
            end = w[-1] in '.?!,'; left = next((k for k in range(1, 9) if i + k < len(o.words) and o.words[i + k][0][-1] in '.?!,'), 9)
            if end or (len(cur) >= 3 and left > 2) or len(cur) >= 5 or tw(line + ' ' + nxt) > CAP_MAX * 1.75: flush()
        flush()
    for i, ch in enumerate(out):
        ch['t0'] = ch['words'][0][1] - 0.03
        ch['t1'] = min(out[i + 1]['words'][0][1] - 0.03 if i + 1 < len(out) else 1e9, ch['words'][-1][2] + 0.42)
    return out

def join_caption(chunks, key, n=2, until=None, start=None):
    """Show the last n pieces of a line as one caption, for a line whose pieces say something else on their own ("I never said" / "it was your house"). `start`: join the n pieces from that one on instead (0 is the first). `until` keeps it on screen up to that second."""
    own = [ch for ch in chunks if ch['key'] == key]; own = own[-n:] if start is None else own[start:start + n]
    for ch in own[1:]: chunks.remove(ch)
    own[0]['words'] = [w for ch in own for w in ch['words']]; own[0]['t1'] = until or own[-1]['t1']
    return chunks

def recut(chunks, cuts):
    """Move the places where captions are cut, so that every piece makes sense on its own ("SHOWS / YOU WHAT'S BEHIND YOU" reads badly). cuts: {line: {old start: new start or None or a list}}, counted in words of that line."""
    out = []; seen = set()
    for ch in chunks:
        k = ch['key']
        if k not in cuts: out.append(ch); continue
        if k in seen: continue
        seen.add(k); own = [c for c in chunks if c['key'] == k]; ws = [w for c in own for w in c['words']]; st = [0]
        for c in own[:-1]: st.append(st[-1] + len(c['words']))
        for old, new in cuts[k].items(): assert old in st, (k, old, st); st.remove(old); st += [] if new is None else new if isinstance(new, list) else [new]
        st = sorted(set(st)) + [len(ws)]; out += [dict(words=ws[i:j], who=ch['who'], key=k) for i, j in zip(st, st[1:])]
    for i, ch in enumerate(out): ch['t0'] = ch['words'][0][1] - 0.03; ch['t1'] = min(out[i + 1]['words'][0][1] - 0.03 if i + 1 < len(out) else 1e9, ch['words'][-1][2] + (.55 if WIDE else .42))
    return out

def wide_chunks(L):
    """Phrases of up to one row, broken at punctuation and at pauses first."""
    out = []
    for o in L.values():
        cur = []
        for i, (w, a, b) in enumerate(o.words):
            cur.append((w.upper(), a, b)); last = i + 1 == len(o.words); gap = 0 if last else o.words[i + 1][1] - b
            rest = []; k = i + 1                                  # the words up to the next punctuation mark
            while k < len(o.words): rest.append(o.words[k][0].upper()); k += 1
            line = ' '.join(x[0] for x in cur)
            nxt = []
            for q in rest:
                nxt.append(q)
                if q[-1] in '.?!,:': break
            if last or w[-1] in '.?!:' or gap > .22 or (w[-1] == ',' and (len(cur) > 2 or tw(line + ' ' + ' '.join(nxt)) > CAP_MAX)) or (nxt and tw(line + ' ' + nxt[0]) > CAP_MAX) or (len(cur) >= 5 and len(nxt) >= 3 and tw(line + ' ' + ' '.join(nxt)) > CAP_MAX):
                out.append(dict(words=cur, who=o.who, key=o.key)); cur = []
    for i, ch in enumerate(out):
        ch['t0'] = ch['words'][0][1] - 0.03; ch['t1'] = min(out[i + 1]['words'][0][1] - 0.03 if i + 1 < len(out) else 1e9, ch['words'][-1][2] + 0.55)
    return out

def draw_caption(c, chunks, t, y=CAP_Y, hide=()):
    if WIDE: return wide_caption(c, chunks, t, y, hide)
    for ch in chunks:
        if ch['t0'] <= t < ch['t1'] and ch['key'] not in hide:
            ws = ch['words']; sp = tw(' '); item = [(w, tw(w[0])) for w in ws]
            wid = lambda r: sum(q[1] for q in r) + sp * (len(r) - 1)
            rows = [item]
            if wid(item) > CAP_MAX and len(item) > 1:  # split where the two rows come out most even
                k = min(range(1, len(item)), key=lambda k: max(wid(item[:k]), wid(item[k:]))); rows = [item[:k], item[k:]]
            pop = out_back((t - ch['t0']) / 0.13, 1.2); z = 0.86 + 0.14 * pop
            with Cam(c, z, CX, y):
                y0 = y - (len(rows) - 1) * 50
                for ri, r in enumerate(rows):
                    wd = sum(q[1] for q in r) + sp * (len(r) - 1); x = CX - wd / 2; yy = y0 + ri * 100
                    for (w, a, b), ww in r: text(c, w, x, yy + 34, CAP_SIZE, PAPER, stroke=13, align='l'); x += ww + sp
                    x = CX - wd / 2
                    for (w, a, b), ww in r:
                        on = a - 0.02 <= t; col = (ch.get('col') or SAY[ch['who']]) if on and t < b + 0.10 else PAPER
                        text(c, w, x, yy + 34, CAP_SIZE, col, align='l'); x += ww + sp
            return

def wide_caption(c, chunks, t, y=CAP_Y, hide=()):
    for ch in chunks:
        if ch['t0'] <= t < ch['t1'] and ch['key'] not in hide:
            ws = ch['words']; sp = tw(' '); wd = [tw(w[0]) for w in ws]; full = sum(wd) + sp * (len(ws) - 1); z = .92 + .08 * out_back((t - ch['t0']) / .13, 1.2)
            with Cam(c, z, CX, y):
                for ink in (1, 0):
                    x = CX - full / 2
                    for (w, a, b), ww in zip(ws, wd):
                        on = a - .02 <= t < b + .10; col = (ch.get('col') or SAY[ch['who']]) if on or (ch.get('col') and t >= a - .02) else PAPER
                        text(c, w, x, y, CAP_SIZE, col, stroke=10 if ink else 0, align='l'); x += ww + sp
            return

# ---------- the night clock (channel signature) ----------
def fmt(m):
    m = int(m) % 1440; h, mi = divmod(m, 60); return f"{(h % 12) or 12}:{mi:02d}", 'AM' if h < 12 else 'PM'
def night_clock(c, minute, m0, m1, a=1.0, pulse=0.0, y=214):
    if a <= 0.01: return
    p = clamp((minute - m0) / (m1 - m0)); x0, x1 = 396, 938
    if a < 0.999: c.push_group()
    rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, 0.82); c.fill()
    hm, ap = fmt(minute)
    text(c, hm, 122, y + 25, 74, PAPER, align='l'); text(c, ap, 128 + tw(hm, 74), y + 25, 36, SUN, align='l')
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source_rgba(1, 1, 1, .16); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgb(0, *rgb('7C8BFF')); g.add_color_stop_rgb(.6, *rgb('C25BB4')); g.add_color_stop_rgb(1, *SUN)
    xp = lerp(x0, x1, p); c.set_source(g); c.move_to(x0, y); c.line_to(max(x0 + .1, xp), y); c.stroke()
    # sunrise goal
    c.save(); c.translate(x1, y); c.set_source_rgb(*SUN)
    for i in range(8):
        c.save(); c.rotate(i * math.pi / 4); rr(c, -4, -39 - 5 * pulse, 8, 15, 4); c.fill(); c.restore()
    c.arc(0, 0, 21 + 3 * pulse, 0, 2 * math.pi); c.fill(); c.restore()
    # moon marker rides the bar
    glow(c, xp, y, 52, rgb('DDE2FF'), .5); c.arc(xp, y, 24, 0, 2 * math.pi); c.set_source_rgb(*mix(rgb('F1F3FF'), SUN_L, ease(ramp(p, .8, 1)))); c.fill()
    c.set_source_rgba(.62, .66, .86, 1 - ease(ramp(p, .8, 1)))
    for dx, dy, r in ((-7, -5, 5), (7, 5, 6.5), (3, -11, 3.2)): c.arc(xp + dx, y + dy, r, 0, 2 * math.pi); c.fill()
    if a < 0.999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)

# ---------- A or B ----------
def choice(c, t, d_in, t_answer, right, cards, timer=(0, 1), y=770):
    """cards: ((label lines), icon fn(c, x, y, s)); right: 0 or 1; t_answer: when the answer lands."""
    done = t >= t_answer; cols = (EMBER, TEAL); names = 'AB'
    wash(c, (0.03, 0.03, 0.10), 0.5 * ease(t / .2))
    for i in (0, 1):
        k = out_back((t - d_in * i) / 0.32, 1.4)
        if t < d_in * i: continue
        x = CX + (-1, 1)[i] * 232; yy = lerp(y + 900, y, k); rot = (-.025, .025)[i]; z = 1.0; al = 1
        if done:
            u = ease((t - t_answer) / .22)
            if i == right: z = 1 + .09 * out_back((t - t_answer) / .3, 2.2); rot *= 1 - u
            else: z = 1 - .1 * u; rot += (-.09, .09)[i] * u; yy += 34 * u
        with Cam(c, z, x, yy, rot=rot):
            rr(c, x - 207, yy - 275 + 12, 414, 550, 46); c.set_source_rgba(0, 0, 0, .35); c.fill()
            rr(c, x - 207, yy - 275, 414, 550, 46); fill_stroke(c, PAPER, 14)
            c.save(); rr(c, x - 200, yy - 268, 400, 536, 40); c.clip(); c.rectangle(x - 210, yy - 280, 420, 322); c.set_source_rgb(*mix(cols[i], PAPER, .72)); c.fill(); c.restore()
            cards[i][1](c, x, yy - 108, 1.0)
            lab = cards[i][0]; sz = 58 if max(tw(q, 58) for q in lab) < 372 else 50
            for j, q in enumerate(lab): text(c, q, x, yy + 128 + (j - (len(lab) - 1) / 2) * (sz * 1.08), sz, INK)
            c.arc(x - 172, yy - 244, 56, 0, 2 * math.pi); fill_stroke(c, cols[i], 13); text(c, names[i], x - 172, yy - 219, 70, PAPER)
            if done and i != right:
                rr(c, x - 207, yy - 275, 414, 550, 46); c.set_source_rgba(.10, .10, .22, .62 * ease((t - t_answer) / .2)); c.fill()
                k2 = out_back((t - t_answer - .05) / .2, 2); c.set_line_cap(cairo.LINE_CAP_ROUND)
                for wd, col in ((58, INK), (34, EMBER)):
                    c.set_line_width(wd); c.set_source_rgb(*col); s = 92 * max(0, k2)
                    c.move_to(x - s, yy - 108 - s); c.line_to(x + s, yy - 108 + s); c.move_to(x + s, yy - 108 - s); c.line_to(x - s, yy - 108 + s); c.stroke()
            if done and i == right:
                k2 = max(0.01, out_back((t - t_answer - .03) / .24, 2.4))
                with Cam(c, k2, x + 150, yy - 240):
                    c.arc(x + 150, yy - 240, 74, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 14)
                    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(22); c.set_source_rgb(*PAPER)
                    c.move_to(x + 115, yy - 238); c.line_to(x + 141, yy - 210); c.line_to(x + 187, yy - 268); c.stroke()
    if timer[0] <= t < t_answer:
        u = (t - timer[0]) / (timer[1] - timer[0]); n = max(1, 3 - int(u * 3)); fr = (u * 3) % 1; yy = y - 385
        with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), CX, yy):
            c.arc(CX, yy, 74, 0, 2 * math.pi); fill_stroke(c, INK, 6, PAPER)
            c.set_line_width(14); c.set_source_rgb(*SUN); c.arc(CX, yy, 62, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - u)); c.stroke()
            text(c, str(n), CX, yy + 30, 88, PAPER)

# ---------- render ----------
def render(draw, total, out, t0=0.0, t1=None, crf=18, preset='veryfast'):
    t1 = total if t1 is None else t1
    s, c = surface(); n0, n1 = round(t0 * FPS), round(t1 * FPS); tmp = out.replace('.mp4', '.part.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int', '-c:v', 'libx264',
                          '-crf', str(crf), '-preset', preset, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000', tmp], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        c.save(); draw(c, n / FPS); c.restore(); s.flush()
        a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W]
        p.stdin.write(cv2.cvtColor(a, cv2.COLOR_BGRA2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out)

def stills(draw, times, out, cols=5, scale=0.3, q=88):
    s, c = surface(); ims = []
    for t in times:
        c.save(); draw(c, t); c.restore(); s.flush()
        a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy()
        im = cv2.resize(a, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.2f}', (8, im.shape[0] - 10), 0, .6, (255, 255, 255), 2, cv2.LINE_AA); ims.append(im)
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]), [cv2.IMWRITE_JPEG_QUALITY, q])
