"""Long 9, One for the Cow: a counting rhyme comes true, one line a night, and line four has been sung wrong for a hundred years.
Timeline, and what pictures and sound (audio_L9.py) both read: how high the water stands (lev9), how many roofs are left (that is counted, not written down), the bell, the hops, the beat of the big crossing."""
import sys, json
import widescreen
from lakeside import *
from rhymefolk import *
from sing_L9 import SONGS, SINGLEAD, KIDS as _K

BEAT = .56                                   # the crossing: one hop is one beat; a line of the rhyme is four beats
SB = .58                                     # the children on the street
CARD = 1.20
PLAN = [('k1', .0, -.10), ('h1', .10, .40), ('h2', .10, .45), ('h3', .10, .50), ('h4', .10, .55), ('title', .20, .90),
        ('a1', .15, .45), ('a2', .12, .40), ('a3', .12, .45), ('a4', .12, .50), ('a5', .12, .05), ('k2a', .0, .0), ('k2b', .0, .0), ('k2c', .0, .0), ('k2d', .0, .0), ('k2e', .0, .15), ('a6', .10, .20), ('b1', .0, .0), ('m1', -.44, .55), ('a7', .12, .45), ('a8', .12, 1.25),
        ('n1a', CARD, .45), ('n1b', .12, .55), ('n1c', .12, .50), ('n1d', .12, .55), ('n1e', .12, .35), ('n1f', .10, 1.70), ('n1g', .12, .50), ('b2', .0, .05), ('n1h', .10, 1.05), ('n1i', .12, .50), ('n1j', .12, .20), ('b3', .05, 1.15),
        ('n2a', CARD, .55), ('n2b', .12, .45), ('n2c', .12, .30), ('t1', .05, 1.70), ('n2d', .10, .55), ('n2e', .12, .55), ('n2f', .12, .45), ('n2g', .12, .55), ('n2h', .12, .70), ('n2i', .15, .45), ('m2', .05, 1.10), ('n2j', .12, 1.25),
        ('n3a', CARD, .55), ('n3b', .12, .25), ('t2', .05, .40), ('n3c', .10, 1.95), ('n3d', .12, .60), ('k3', .0, .10), ('n3e', .15, .50), ('n3f', .12, 1.60), ('n3g', .15, 2.00), ('n3i', .12, .75), ('n3j', .15, .75), ('n3k', .12, .75), ('n3l', .12, .75), ('t3', .05, 1.40),
        ('n4a', CARD, .45), ('n4b', .12, .65), ('n4c', .12, 1.20), ('n4d', .12, .20), ('k4', .0, -.25), ('t4', .05, .50), ('n4e', .12, .70), ('n4f', .12, .10), ('b4', .0, -.38), ('n4g', .05, .40), ('b5', .12, .55), ('n4h', .15, .55), ('b6', .0, .75), ('m3', .05, .70), ('n4i', .15, .85), ('n4j', .15, 1.20), ('n4k', .15, 1.35), ('n4l', .12, 1.75), ('n4m', .12, 1.25), ('n4n', .12, .55), ('n4o', .12, .25),
        ('c1', 0, 0), ('c2', 0, 0), ('c3', 0, 0), ('c4', 0, 0), ('c5', 0, 0), ('c6', 0, 0), ('c7', 0, 0), ('n4p', .45, .60), ('r1', 0, 0), ('r2', 0, 0), ('r3', 0, 0), ('r4', 0, 0), ('r5', 0, 0), ('r6', 0, 0), ('r7', 0, 0), ('n4r', .60, .60), ('n4s', .12, .70), ('n4t', .12, .55),
        ('n4u', 0, .70), ('n4v', .12, .75), ('n4w', .12, .45), ('n4x', .12, .30), ('b7', .05, .30), ('n4y', 0, .85), ('n4z', .12, .80), ('n4q', .12, .30), ('k5a', 0, 0), ('k5b', 0, 0), ('k5c', 0, 0), ('k5d', 0, 0), ('k6a', 0, 0), ('k6b', 0, 1.10),
        ('p0', .12, .60), ('p1', .12, .55), ('p2', .12, .85), ('p3', .15, 1.60), ('p4', .12, .75), ('p5', .12, .70), ('p6', .15, 1.45), ('p7', .12, .65), ('b8', .15, 1.75),
        ('e1', .12, .25), ('k7', .0, .35), ('e2', .15, 1.15), ('e3', .15, .30), ('k8', .0, .05), ('e4', .12, .15), ('o1', .0, .0), ('y1', -.42, .65), ('e5', .15, 4.1)]
SAY.update(hush=SUN, birdie=rgb('CDB8FF'), mabel=rgb('FFB08A'), mabelsoft=rgb('FFB08A'), todd=rgb('9CC8FF'), kids=rgb('8DF5C8'), town=rgb('8DF5C8'), newkids=rgb('8DF5C8'), newkid=rgb('8DF5C8'), oldmabel=rgb('FFB08A'))
ROWS9 = {r['key']: r for r in json.load(open('audio/L9/lines.json'))}
def timeline9():
    """Like timeline() in engine.py, but some lines have to start on the beat: the songs, the counting, the crossing. first beat = the first beat of `c1`."""
    L_, t, out, marks = {}, .08, {}, {}; g0 = None
    bar = lambda x, n=4: g0 + math.ceil((x - g0) / (n * BEAT) - 1e-6) * n * BEAT
    for key, gap, hold in PLAN:
        r = ROWS9[key]; a = t + (gap * .7 if 0 < gap < .2 else gap); lead = SINGLEAD if r.get('sung') else 0.0
        if key in ('k2b', 'k2c', 'k2d', 'k2e'): a = L_['k2' + chr(ord(key[-1]) - 1)].t0 + 4 * SB
        if key == 'c1': g0 = a + .05; a = g0
        if key[0] == 'c' and key[1:].isdigit(): a = g0 + (0, 1, 2, 3, 4, 5, 7)[int(key[1]) - 1] * BEAT
        if key == 'r1': marks['ZOOM'] = a = bar(t, 2)
        if key[0] == 'r' and key[1:].isdigit(): a = marks['ZOOM'] + (0, 2, 4, 6, 7, 8, 10)[int(key[1]) - 1] * BEAT
        if key == 'n4u': marks['CROSS'] = bar(t, 2); a = marks['CROSS'] + 8 * BEAT + .10
        if key == 'n4y': marks['SOLO'] = bar(t, 2); a = marks['SOLO'] + 10 * BEAT
        if key == 'k5a': marks['SING'] = bar(t, 2); a = marks['SING'] - lead
        if key in ('k5b', 'k5c', 'k5d', 'k6a'): a = marks['SING'] + 4 * BEAT * ('k5b', 'k5c', 'k5d', 'k6a').index(key) + 4 * BEAT - lead
        if key == 'k6b': marks['HOME'] = L_['k6a'].t0 + lead + 5 * BEAT; a = marks['HOME'] - lead - BEAT      # "and you're" is the upbeat
        o = Line(); o.key = key; o.who = r['who']; o.t0 = a; o.t1 = a + r['dur']; o.hold = hold; o.words = [(w, a + p, a + q) for w, p, q in r['words']]; o.wav = f'audio/L9/{key}.wav'; o.sung = r.get('sung', False); o.at = (lambda o: lambda i: o.words[i][1])(o); L_[key] = o
        t = (o.words[-1][2] if key[0] in 'cr' and key[1:].isdigit() else o.t1) + (hold * .90 if 0 < hold < 1.3 else hold)
        if key == 't4': marks['x'] = 0
    marks['G0'] = g0; return L_, t, marks
L, TOTAL, MK = timeline9()
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
G = lambda n: MK['G0'] + n * BEAT      # beat n of the crossing music
ZOOM, CROSS, SOLO, SINGT, HOMET = MK['ZOOM'], MK['CROSS'], MK['SOLO'], MK['SING'], MK['HOME']
FIVET = S0('k6a') + SINGLEAD           # he jumps
CS = {1: S0('n1a') - CARD, 2: S0('n2a') - CARD, 3: S0('n3a') - CARD, 4: S0('n4a') - CARD, 5: S0('p0') - .05, 6: S0('e1') - .05, 7: S0('e3') - .05}
CH = caption_chunks(L)
# ---------------- the water ----------------
LV = [(0, 14.5), (S1('title') + .8, 14.5), (S1('title') + .81, 0), (CS[1] - .01, 0), (CS[1], 2.6), (S1('n1c'), 4.0), (S0('n1e'), 5.0), (S1('n1e'), 11.5), (S0('n1f'), 13.2), (CS[2] - .01, 14.0), (CS[2], 14.0), (S0('n2a') + 1.6, 14.0), (Z('n2a', 14), 21.0), (CS[3] - .01, 23.0), (CS[3], 30.0), (S1('n3a'), 31.0), (CS[4] - .01, 33.0), (CS[4], 34.6), (S0('n4c'), 35.0), (S0('n4n'), 35.2), (CROSS, 35.3), (S0('n4y'), 35.7), (A('n4z', 12), 36.0), (SINGT, 36.3), (HOMET, 36.6), (S0('p1'), 36.9), (A('p1', 4), 37.0), (CS[6], 37.0), (CS[6] + .01, 0), (TOTAL, 0)]
def lev9(t):
    for (a, x), (b, y) in zip(LV, LV[1:]):
        if t <= b: return lerp(x, y, ramp(t, a, b))
    return LV[-1][1]
T_CHURCH = A('n3f', 6)                       # the church gets up
def churchup(t): return t < T_CHURCH
def count9(t): return roofs9(lev9(t), churchup(t))
# ---------------- the bell ----------------
BELLS = [(S1('n3c') + .15, 1.0), (S1('n3c') + 1.45, .95), (Z('n3d', 2) + .25, .85), (S1('n3d') + .30, .55)] + [(S1('n3f') + .45, .70), (S0('n3g') - .25 + .0, .0)][:1] + [(Z('n3g', 6) + .10, .40), (S1('n3g') + .75, .30), (S1('n3g') + 2.05, .20)]
def bellrot(t, amp=.42):
    """The angle of the bell: it swings on after every stroke."""
    v = 0.0
    for a, g in BELLS:
        if t >= a - .35: u = t - a; v += amp * g * math.cos((u) * 4.6) * math.exp(-max(0, u) / 1.6) * ease((u + .35) / .35)
    return v
# ---------------- clock ----------------
HM = [(0, 23 * 60 + 58), (S1('title') + .8, 24 * 60), (CS[1], 22 * 60 + 2), (S0('n1c'), 22 * 60 + 14), (S1('n1d'), 22 * 60 + 40), (S0('n1e'), 23 * 60 + 46), (S0('n1f'), 24 * 60 + 5), (S1('n1h'), 24 * 60 + 20), (S0('n1i'), 24 * 60 + 50), (CS[2] - .002, 27 * 60 + 10), (CS[2], 18 * 60), (S1('n2a'), 18 * 60 + 5), (S0('n2b'), 18 * 60 + 30), (S1('n2e'), 19 * 60 + 40), (S0('n2f'), 20 * 60 + 5), (S0('n2g'), 21 * 60 + 58), (CS[3] - .002, 22 * 60 + 20), (CS[3], 21 * 60), (S1('n3b'), 21 * 60 + 40), (S0('n3c'), 21 * 60 + 52), (S1('n3c'), 22 * 60 + 3), (S0('n3f'), 22 * 60 + 9), (S0('n3i'), 22 * 60 + 21), (CS[4] - .002, 22 * 60 + 40), (CS[4], 19 * 60), (S1('n4a'), 19 * 60 + 2), (S0('n4b'), 19 * 60 + 5), (S1('n4b'), 20 * 60), (S0('n4c'), 23 * 60), (S0('n4e'), 23 * 60 + 4), (S0('n4n'), 23 * 60 + 25), (CROSS, 24 * 60 + 2), (S0('n4w'), 24 * 60 + 50), (S1('n4w'), 27 * 60 + 30), (SOLO, 28 * 60 + 40), (S0('n4z'), 29 * 60), (HOMET, 29 * 60 + 11), (S0('p1'), 29 * 60 + 58), (A('p1', 3), 30 * 60), (S0('p3'), 30 * 60 + 20), (A('p3', 4), 30 * 60 + 41), (S0('p5'), 31 * 60 + 30), (CS[6], 32 * 60)]
minute9 = clock(HM)
T_SUN = A('p3', 3)                           # the sun
# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def popt(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def eas(u, d, a, b): return lerp(a, b, ease(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def hopk(p): p = p % 1.0; return max(0.0, 4 * p * (1 - p)) if p < 1 else 0.0      # one hop: 0 on the ground, 1 at the top
def flash9(t, times):
    """Lightning: light that comes twice."""
    v = 0.0
    for a in times: u = t - a; v = max(v, (math.exp(-u / .05) if 0 <= u else 0), (.75 * math.exp(-(u - .13) / .12) if u >= .13 else 0))
    return v
FLASHES = [.10, S0('h3') + .35, S0('title') + .05, S0('n1f') + .02, S0('n1h') + 1.62]
RECUT = {'n2a': {8: 10}, 'n3e': {12: 10}, 'b5': {19: 17}, 'n4n': {15: 14}, 'n4o': {5: 3, 14: 13}, 'n4u': {10: 8}, 'n4v': {10: 8}, 'p0': {10: 9}, 'p5': {15: 12}, 'k7': {5: 4}, 'k2c': {5: 4}, 'k3': {5: 4}, 'k5c': {5: 4}, 'a2': {21: 20}, 'a7': {13: None}, 'n4l': {10: None}}
CH = recut(CH, RECUT) if RECUT else CH
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('cards', {k: round(v, 1) for k, v in CS.items()}); print({k: round(v, 2) for k, v in MK.items()}, 'five', round(FIVET, 2), 'sun', round(T_SUN, 2))
    print('roofs', [(round(q, 1), count9(q)) for q in (S0('n1i'), S1('n2a'), S0('n3b'), S0('n4a') + 1)])
