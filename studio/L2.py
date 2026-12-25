"""Long 2, put together: every shot, the clock and the five lights on top, captions. Timeline, light signals: L2_base.py. Shots: L2_a.py, L2_b.py, L2_c.py. Set pieces: lookout.py."""
import sys
from L2_base import *
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L2_{part}')
    except ModuleNotFoundError: continue
    SHOTS += next(getattr(m, n) for n in dir(m) if n.startswith('SHOTS_'))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]

# ---------------- the clock, in minutes since midnight before night one ----------------
D = 1440
KEYS = [(0, 1060), (CS[1], 1068), (S0('n1b'), 1085), (S0('n1c'), 1100), (S0('n1d'), 1120), (S0('n1f'), 1150), (S0('n1g'), 1190), (S0('n1h') - .25, 1230), (S0('n1h'), 1260), (S0('n1j'), 1261), (S0('n1n'), 1265), (CS[2] - .35, 1290),
        (CS[2], D + 1030), (S0('n2b'), D + 1085), (S0('n2d'), D + 1096), (S0('n2g'), D + 1101), (S0('n2h'), D + 1112), (A('n2h', 10), D + 1141), (S1('n2h'), D + 1220), (S0('n2i') - .1, D + 1260), (S0('n2j'), D + 1266), (A('n2j', 5) - .1, D + 1300), (A('n2j', 6), 2 * D), (CS[3] - .3, 2 * D + 4),
        (CS[3], 2 * D + 385), (S0('n3b'), 2 * D + 415), (A('n3b', 9) - .2, 2 * D + 480), (A('n3b', 10), 2 * D + 720), (S0('n3d'), 2 * D + 735), (S0('n3e'), 2 * D + 750), (S0('n3f') - .2, 2 * D + 900), (S0('n3f'), 2 * D + 1260), (S0('n3h'), 2 * D + 1266), (CS[4] - .3, 2 * D + 1310),
        (CS[4], 3 * D + 390), (S0('n4b'), 3 * D + 440), (S0('n4c'), 3 * D + 900), (S0('n4d') - .2, 3 * D + 1010), (S0('n4d'), 3 * D + 1260), (S0('n4e'), 3 * D + 1264), (A('n4e', 8) - .2, 3 * D + 1270), (A('n4e', 8), 3 * D + 1320), (A('n4e', 10) - .1, 3 * D + 1322), (A('n4e', 10) + .1, 3 * D + 1380), (A('n4e', 11) - .1, 3 * D + 1382), (A('n4e', 11) + .1, 4 * D), (S0('n4f'), 4 * D + 60), (CS[5] - .3, 4 * D + 338),
        (CS[5], 4 * D + 352), (S0('n5b'), 4 * D + 375), (S0('n5c'), 4 * D + 400), (A('n5c', 14), 4 * D + 480), (A('n5c', 24) - .15, 4 * D + 900), (A('n5c', 25), 4 * D + 1260), (S0('n5g'), 4 * D + 1272), (S0('n5m'), 4 * D + 1290), (S0('n5o'), 4 * D + 1296), (S0('n5r') - .1, 4 * D + 1301), (S0('n5s'), 4 * D + 1310), (S0('n5t'), 4 * D + 1350),
        (S0('n6a') - .1, 4 * D + 1405), (S0('n6b'), 4 * D + 1412), (A('n6b', 10) - .2, 5 * D + 60), (A('n6b', 11) + .1, 5 * D + 240), (S1('n6b') + .3, 5 * D + 242), (A('n6c', 3), 5 * D + 350), (T_MIR, 5 * D + 372), (S0('n7a') - .5, 5 * D + 380), (S0('n7a') - .1, 5 * D + 1235), (S0('n7b') - .1, 5 * D + 1250), (S0('n7b') + .1, 5 * D + 1260), (TOTAL, 5 * D + 1275)]
KEYS = sorted(KEYS); minute = clock(KEYS)
T_FIRE, T2, T4 = A('n3d', 28) - .05, Z('n3f', 7) - .30, Z('n4d', 6) - .30       # the moments a light is gone for good
T3 = A('n5o', 12) + .04; T_SUN = A('n6c', 3) + .2
BACK = {3: sig('n7', 3)['t0'], 1: sig('n7', 1)['t0'], 2: sig('n7', 2)['t0'], 4: sig('n7', 4)['t0'], 5: sig('n7', 5)['t0']}
def state(n, t):
    """How the light of tower n stands in the row at the top: 1 on, 0 gone, 'fire'."""
    if t >= BACK[n]: return 1
    if n in (3, 5) and T_REP + .2 < t < S0('n7a') - .4: return 1
    if n == 3 and T_MIR < t < S0('n7a') - .4: return 1
    if n == 1: return 'fire' if T_FIRE <= t < S0('n6a') - .5 else (0 if t >= S0('n6a') - .5 else 1)
    return 0 if t >= {2: T2, 3: T3, 4: T4, 5: T_OUT}[n] else 1
def lights_hud(c, t, a=1.0):
    """NIGHT n and the clock on the left, the five lights of the valley on the right. Yours is the one with the cap."""
    if a <= .01: return
    if a < .999: c.push_group()
    n = max([k for k, q in CS.items() if t >= q - .01], default=1); lab = f'NIGHT {n}' if t < T_SUN else ('MORNING' if t < S0('n7a') - .3 else 'THAT NIGHT'); hm, ap = fmt(minute(t)); w1 = tw(lab, 40); w2 = tw(hm, 40); w3 = tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + 7 + w3 + 30
    rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    wd = 5 * 72 + 24; x0 = W - 44 - wd; rr(c, x0, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill()
    for i in range(1, 6):
        x = x0 + 48 + (i - 1) * 72; s = state(i, t); q = flash(i, t); r = 21; gone = {1: T_FIRE, 2: T2, 3: T3, 4: T4, 5: T_OUT}[i]; bump = max(0, 1 - abs(t - gone - .12) / .3)
        if s == 1: glow(c, x, 68, 46 + 34 * q, TC[i], .55 + .45 * q); c.arc(x, 68, r + 3 * q, 0, 2 * math.pi); fillc(c, mix(TC[i], (1, 1, 1), .55 * q)); text(c, str(i), x, 80, 34, INK)
        elif s == 'fire': glow(c, x, 68, 44, rgb('FF6A2A'), .7); flame(c, x, 90, 46 * (1 + .5 * bump), t, 1, 1)
        else: c.arc(x, 68, r + 12 * bump, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .30 + .6 * bump); c.set_line_width(4); c.stroke(); text(c, str(i), x, 80, 34, mix(INK, PAPER, .38))
        if i == 3: c.save(); c.translate(x, 61); c.scale(.86, .86); cap(c, r * .98, 3.4, True); c.restore()
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_five', 's_people', 's_nineblink', 's_fourback', 's_three', 's_two', 's_onelight', 's_wont', 's_title', 's_side5', 's_radio5', 's_door5', 's_look5', 's_pack5', 's_first', 's_flash34', 's_end'}
END_HUD = S0('n7j') + 1.0
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_SUN + .6, T_SUN + 3.0)) if t < S0('n7a') - .5 else 0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f.__name__ not in NOHUD: lights_hud(c, t, ease((t - CS[1] - .1) / .3) * (1 - ease(ramp(t, END_HUD, END_HUD + .4))))
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'Five lights')] + [(CS[n], s) for n, s in enumerate(('Night 1: Everybody blinks OK', 'Night 2: The stool with the glass feet', 'Night 3: Water dogs', 'Night 4: One light left', 'Night 5: What it really says'), 1)] + [(S0('n6a') - .35, 'Morning: The other shore'), (S0('n7a') - .45, 'Nine o\'clock')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L2.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L2_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
