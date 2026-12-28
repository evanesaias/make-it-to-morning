"""Long 8, Only One Night: a job at the South Pole for one night, and the night lasts six months. On the radio somebody says good morning: June, at the other end of the world, where the sun has just come up.
Timeline and the things that pictures and sound (audio_L8.py) both read: who knocks when, where the sunflower looks and so how loud the radio is (vol8), which day it is, when the bed rolls."""
import sys, json
import widescreen
from poleviews import *

CARD = 1.35      # how long NIGHT 1 stands there before he says it
PLAN = [('h1', .45, .25), ('h2', .10, .30), ('h3', .10, .60), ('h4', .10, .45), ('h5', .10, .80), ('j0', .10, .60), ('title', .30, 1.15),
        ('n1a', CARD, .45), ('n1b', .12, .50), ('n1c', .12, .90), ('n1d', .30, 1.10), ('j1', .10, .60), ('n1e', .10, .45), ('j2', .15, .50), ('n1f', .12, .45), ('n1g', .15, .70), ('n1h', .12, .55), ('j3', .20, .95), ('n1i', .15, 1.75), ('n1j', .15, .50), ('n1k', .10, .45), ('j4', .15, 1.05),
        ('n2a', 1.60, .55), ('n2b', .15, .70), ('n2c', .15, .75), ('j5', .15, .45), ('n2d', .15, .75), ('n2e', .15, 1.00), ('n2f', .10, .25), ('j6', .10, .90), ('n2g', .15, .60), ('j7', .15, 2.10), ('n2h', .10, 1.00), ('n2i', .20, .60), ('n2j', .12, 1.30), ('n2k', .10, 1.10), ('n2l', .15, 1.30),
        ('n3a', CARD, .30), ('j8', .10, .65), ('n3b', .12, .70), ('n3c', .12, .90), ('n3d', .15, .45), ('j9', .10, .80), ('n3e', .15, 8.00), ('n3f', .15, 3.80), ('n3g', .20, .25), ('j10', .10, .90), ('n3h', .20, 1.60),
        ('n4a', 1.60, .90), ('n4b', .15, .95), ('n4c', .12, .60), ('n4d', .12, .80), ('n4e', .15, .70), ('n4f', .15, .80), ('n4g', .20, 1.60), ('n4h', .20, .80), ('n4i', .15, .60), ('n4j', .15, 1.70), ('j11', .20, 1.10), ('n4k', .25, 1.00), ('j12', .20, .80), ('n4l', .20, 1.50),
        ('n5a', CARD + .15, .30), ('j13', .10, 1.10), ('n5b', .12, .30), ('j14', .10, .60), ('n5c', .12, 2.60), ('n5d', .15, .70), ('n5e', .15, .75), ('n5f', .15, 1.10), ('n5g', .20, .70), ('n5h', .15, 1.60), ('j15', .10, .80), ('n5i', .10, 1.10), ('j16', .10, .90), ('n5j', .15, .70), ('j17', .15, .90), ('n5k', .12, 1.10),
        ('m1', .30, 2.60), ('j18', .10, .60), ('m2', .12, 1.60), ('m3', .15, 1.10), ('m4', .15, .90), ('j19', .15, 1.40), ('m5', .15, 1.10), ('m6', .15, 1.70),
        ('m7', 1.75, .80), ('j20', .15, 1.50), ('m8', .15, .80), ('m9', .15, 3.30), ('m10', .15, .90), ('m11', .15, 3.00), ('m12', .15, .90), ('j22', .15, 1.30), ('m13', .15, 1.00), ('m14', .15, 1.00), ('j21', .15, .90), ('m15', .20, 11.0)]
SAY.update(hush=SUN, june=rgb('FF9FC0'), junesoft=rgb('FF9FC0'))
L, TOTAL = timeline('L8', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {1: S0('n1a') - CARD, 2: S0('n2a') - 1.60, 3: S0('n3a') - CARD, 4: S0('n4a') - 1.60, 5: S0('n5a') - CARD - .15, 6: S0('m7') - 1.75}      # the cards: five times NIGHT 1, then NIGHT 2
CH = caption_chunks(L)

# ---------------- what pictures and sound share ----------------
KN = .30                                     # between the two knocks of a pair
K_FIRST = Z('n2h', 7) + .30                   # "Twice.": his, then hers
KNOCKS = [(K_FIRST, 'him'), (K_FIRST + 1.0, 'june'), (Z('n3h', 4) + .35, 'him'), (S1('n5c') + .30, 'him'), (S1('n5c') + 1.45, 'june'), (Z('n5f', 11) + .22, 'him'), (S1('m9') + .30, 'june'), (S1('m9') + 2.75, 'door')]
T_DOOR = KNOCKS[-1][0]
def knocku(t, who): return min([t - q for q, w in KNOCKS if w == who and t >= q] or [99])
def knockhand(t, who, d=.14):
    """How far the hand is raised right before a knock, 0 on the floor."""
    v = 1.0
    for q, w in KNOCKS:
        if w != who: continue
        for q2 in (q, q + KN):
            if q2 - d <= t < q2 + .10: v = min(v, abs(t - q2) / d if t < q2 else (t - q2) / .10)
    return clamp(v)
# where the sunflower looks: -1 the window (left), 1 the heater (right). The ribbon ties it to the knob, so this is also the volume
BED0, BED1 = A('n3g', 13) - .25, A('j10', 17)      # he pushes the bed from the window to the heater, and June fades out
FD = [(0, .0), (S0('n2l'), .0), (S1('n2l') - .4, -.75), (BED0 + .2, -.80), (S1('j10') - .25, .92), (S0('n4e') + 1.0, .92), (S1('n4j') + .35, .92), (S1('n4j') + 1.55, -1.0), (S0('j12') + .9, -1.0), (S1('j12') - .25, .92), (S0('n5g') - .05, .92), (S1('n5g') + .30, .30), (A('n5h', 8) - .10, -.55), (S1('n5h') + .90, -1.0), (S0('m1'), -1.0)]
def fdir8(t):
    for (a, x), (b, y) in zip(FD, FD[1:]):
        if t <= b: return lerp(x, y, ease(ramp(t, a, b)))
    return FD[-1][1]
def vol8(t):
    """The knob, 0 to 1."""
    return clamp((.92 - fdir8(t)) / 1.72) if t >= S1('n2l') - .4 else .80
def bedx8(t): return lerp(BEDL, BEDR, ease(ramp(t, BED0, BED1)))
T_PLUG = Z('n5f', 18)                        # his hand is on the plug
T_SUNUP = S1('m1') + .15                     # morning
T_DANCE, T_DANCE1 = S1('n3e') + .35, S1('n3f') + 3.70
T_DANCE2 = S1('m15') + .55                    # they dance again, in one room
BEAT8 = 60 / 104                             # the waltz: a quarter note; three of them are a bar
T_OPEN = S1('m11') + .35                     # the door opens
T_JUMP = S0('m13')
# ---------------- days ----------------
DAYS = [(0, -34), (S0('h3') - .3, -34), (S0('h3') - .29, 0), (CS[1] - .01, 0), (CS[1], -34), (S0('n1c'), -14), (S1('n1c'), -1.6), (S0('n1d'), 0), (S1('j4') + .9, 0), (CS[2], 30), (S0('n2b'), 41), (S0('n2c'), 42), (S1('n2c'), 58), (S0('j5'), 59), (S0('n2d') - .1, 59), (S0('n2d'), 60), (S0('n2f') - .05, 61), (S0('n2f'), 62), (S1('j7'), 62), (S0('n2i') - .3, 63), (S0('n2j') - .1, 66), (S0('n2j'), 76), (S1('n2k'), 77), (S0('n2l') - .1, 78), (S0('n2l'), 80),
        (CS[3], 81), (S0('n3b'), 83), (S0('n3c'), 86), (S0('n3d') - .1, 88), (S0('n3d') + .1, 91), (Z('n3h', 4) + 1.2, 91), (Z('n3h', 4) + 1.5, 92), (S1('n4c'), 92), (A('n4d', 27) - .2, 92), (S1('n4d') + .3, 101), (S1('n4l'), 101), (CS[5], 108), (S0('n5b'), 112), (S1('n5c') + 2.2, 150), (S0('n5d') - .02, 151), (S0('n5d'), 161), (S0('n5f') - .1, 162), (S0('n5f'), 162), (S1('n5j'), 162), (S0('n5k'), 163), (S0('m1') - .1, 164), (S1('m1') + .1, 183), (S1('m2'), 183), (S0('m3'), 184), (S1('m3'), 186.5), (S1('m4') + .3, 187), (S1('j19') + 1.2, 187), (S0('m5'), 204), (S1('m5'), 212), (S0('m6') - .05, 214), (S0('m6'), 232), (S1('m6'), 232), (CS[6], 246), (TOTAL, 246)]
def day8(t):
    for (a, x), (b, y) in zip(DAYS, DAYS[1:]):
        if t <= b: return lerp(x, y, ramp(t, a, b))
    return DAYS[-1][1]
def turn8(t): return t * .035                # everything in the sky goes round

# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def cam(u, d, a, b): return lerp(a, b, ease(u / d))
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def at_(t, a, d=.4): return ease((t - a) / d)
CH = recut(CH, dict(h3={5: 6}, h5={6: 3}, n1h={5: 3}, n1k={5: 4}, n2b={12: 13}, n2c={36: 34}, j5={18: 16}, n2g={24: 22}, n2i={5: 4}, n3a={10: 8}, j8={6: None}, n3c={22: 19}, j10={14: 12}, n4j={20: 18}, n5d={15: 13}, n5e={6: 4}, m8={6: 2}))      # so that every piece can stand alone
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('cards', {k: round(v, 1) for k, v in CS.items()}); print('knocks', [(round(a, 1), b) for a, b in KNOCKS]); print('bed', round(BED0, 1), round(BED1, 1), 'dance', round(T_DANCE, 1), round(T_DANCE1, 1), 'plug', round(T_PLUG, 1))
