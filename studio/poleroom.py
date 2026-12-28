"""The inside of the two huts of Long 8, one room for every shot: `room8(c, t, 'him' or 'june', ...)`, a dome cut open, drawn in its own coordinates (0..2400 wide, people stand on y = 900). Window on the left, door on the right, between them the flower,
the radio with the volume knob, lamp, freezer, heater. The bed has wheels: `bed` is where it stands. Look(c, x, y, z) is the camera. `twin8` shows both ends of the world at once, feet to feet, with a thin planet between them."""
from polefolk import *
FL8, CUT8, DESK8 = 900, 944, 640      # where people stand, where the floor is cut, top of the desk
WINX, WINY, WINR = 430, 430, 150
CANX, RADX, RADS = 838, 1094, 330     # soup can, radio
KNOB8 = (RADX - .300 * RADS, DESK8 - .235 * RADS); TIE8 = (KNOB8[0] - .072 * RADS, KNOB8[1] - .062 * RADS)      # where the ribbon goes round the knob
LAMP8, HEAT8, DOOR8, FREEZE8 = (1306, 196), 1800, 2064, 1530
BEDL, BEDR = 318, 1452                 # the bed under the window, the bed by the heater
WALL = {'him': dict(a='6A4474', b='5A3866', rib='43284F', line='7E568A', floor='B0774F', floor2='8A5636', out='E23B3B', desk='D99A5B', radio='8FD1B5', quilt='2F6FD0', q2='FFF1DC', door='D8343C'),
        'june': dict(a='FFF0BE', b='FFE39A', rib='EBBB62', line='FFFAE6', floor='E8B98A', floor2='C98F5C', out='FFC83A', desk='E9A978', radio='FF9FB6', quilt='FF6F96', q2='FFF6E9', door='E39A1E')}

def radio8(c, x, y, s, t=0.0, who='him', vol=.8, on=1.0, talk=0.0, col=None, lw=.018, label=True, web=0.0, num=True, ring=False):
    """The radio. x, y: middle of its foot; s: width. vol 0..1 is the knob (0 to 10), talk: how hard the speaker works. It has one knob, and that one is the volume."""
    W_ = WALL[who]
    with At(c, x, y, s):
        ink = inkk(); [(rr(c, k * .36 - .05, -.03, .10, .035, .01), fs(c, '3C4468', lw * .7)) for k in (-1, 1)]
        curve(c, 'M-.22 -.60 C-.22 -.70 .22 -.70 .22 -.60', .040, ink, 1, 1); curve(c, 'M-.22 -.60 C-.22 -.70 .22 -.70 .22 -.60', .018, 'C9D0EE')
        rr(c, -.5, -.60, 1.0, .575, .07); fs(c, col or W_['radio'], lw); rr(c, -.455, -.555, .91, .485, .045); fs(c, 'FFF6E4', lw * .8)
        rr(c, -.13, -.515, .54, .155, .025); g = cairo.LinearGradient(0, -.515, 0, -.36); a = mix(Q('5A4A3A'), rgb('FFC65A'), on); g.add_color_stop_rgb(0, *mix(a, (1, 1, 1), .25 * on)); g.add_color_stop_rgb(1, *mix(a, rgb('FF8A3C'), .35 * on)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        [ln(c, [(-.10 + .046 * i, -.39), (-.10 + .046 * i, -.435 - .025 * (i % 5 == 0))], .008, ink, .8, 1) for i in range(11)]; nx = .16 + .012 * math.sin(t * 9) * talk; ln(c, [(nx, -.505), (nx, -.37)], .013, 'E23B3B', 1, 1)
        # speaker: slots that shake when somebody talks
        for i in range(6): yy = -.315 + .038 * i; w = .245 * math.sqrt(max(0, 1 - ((i - 2.5) / 3.6) ** 2)); q = .010 * talk * math.sin(t * 60 + i * 2); ln(c, [(.155 - w + q, yy), (.155 + w + q, yy)], .019, mix(rgb('3C4468'), rgb('FF6438'), .35 * talk))
        # the knob
        kx, ky = -.300, -.235; an = lambda v: math.pi * (.75 + 1.5 * v)
        for i in range(11): b = an(i / 10); ln(c, [(kx + .098 * math.cos(b), ky + .098 * math.sin(b)), (kx + (.122 if i % 5 else .130) * math.cos(b), ky + (.122 if i % 5 else .130) * math.sin(b))], .010, ink, 1, 1)
        if num: text(c, '0', kx - .116, ky + .128, .040, INK); text(c, '10', kx + .122, ky + .128, .040, INK)
        disc(c, kx, ky, .083); fs(c, 'E8743E', lw); (disc(c, kx, ky, .083), c.set_source_rgb(*inkk()), c.set_line_width(.050), c.stroke(), disc(c, kx, ky, .083), c.set_source_rgb(*Q('F0283C', max(.75, AMB[0]))), c.set_line_width(.028), c.stroke()) if ring else None; disc(c, kx, ky, .056); fs(c, 'FF9A5E', lw * .5); b = an(vol); ln(c, [(kx + .020 * math.cos(b), ky + .020 * math.sin(b)), (kx + .070 * math.cos(b), ky + .070 * math.sin(b))], .022, ink, 1, 1); ln(c, [(kx + .024 * math.cos(b), ky + .024 * math.sin(b)), (kx + .066 * math.cos(b), ky + .066 * math.sin(b))], .009, 'FFFFFF', 1, 1)
        if label: text(c, 'VOLUME', kx, -.084, .036, INK, track=.001)
        disc(c, .36, -.10, .018); fs(c, mix(rgb('5A2A2A'), rgb('FF4A3A'), on), lw * .6, 1)
        if web > .02: [ln(c, P, .005, 'E8EEFA', .85 * web) for P in ([(.5, -.60), (.30, -.36)], [(.5, -.60), (.5, -.30)], [(.5, -.60), (.20, -.57)], [(.40, -.585), (.42, -.505), (.5, -.46)], [(.31, -.575), (.36, -.43), (.5, -.37)])]
    if on > .02: glow(c, x + .14 * s, y - .44 * s, s * .55, rgb('FFB04A'), .34 * on)
def mic8(c, x, y, s, rot=0.0, cord=None, on=0.0):
    """A hand microphone on a curly cord. cord: where it is plugged in."""
    if cord:
        P = sagline((x, y + s * .5), cord, 40 + .16 * abs(cord[0] - x), 60); Pc = [(px + s * .085 * math.sin(i * 1.9), py + s * .075 * math.cos(i * 1.9)) for i, (px, py) in enumerate(P)]; line(c, Pc, s * .11, inkk()); line(c, Pc, s * .055, Q('3C4468'))
    with At(c, x, y, s, rot): rr(c, -.24, -.42, .48, .90, .16); fs(c, '4A5488', .075); [ln(c, [(-.11, -.24 + .13 * i), (.11, -.24 + .13 * i)], .055, '1C2650') for i in range(4)]; rr(c, -.30, .04, .10, .26, .04); fs(c, mix(rgb('FF9A5E'), rgb('FF4A3A'), on), .05)
def lamp8(c, x, y, s=1.0, on=1.0, sw=0.0, ball=0.0, t=0.0):
    """The ceiling lamp; ball: the mirror ball from the pole hangs under it."""
    with At(c, x, y, s, sw):
        ln(c, [(0, -500), (0, -40)], 9, inkk(), 1, 1)
        if ball < .5:
            glow(c, 0, 26, 420, rgb('FFE2A0'), .55 * on); sv(c, 'M-22 -46 L22 -46 L92 26 L-92 26 Z'); fs(c, 'FFC83A', 9); oval(c, 0, 28, 62, 16); fillc(c, mix(Q('8A7A5A'), rgb('FFFBE6'), on)); disc(c, 0, 34, 24); fillc(c, mix(Q('B0A890'), rgb('FFFFF4'), on)); c.set_source_rgb(*inkk()); c.set_line_width(6); c.stroke()
        else: mirror8(c, 0, 50, 92, t)
def mirror8(c, x, y, r, t=0.0):
    """The mirror ball, turning."""
    disc(c, x, y, r); fill_stroke(c, rgb('6E7CB4'), r * .10, inkk()); c.save(); disc(c, x, y, r * .95); c.clip()
    for j in range(-5, 6):
        yy = y + j * r * .19; w = math.sqrt(max(0, 1 - (j * .19) ** 2)) * r; n = 11
        for i in range(n): a = (i / n * math.pi + t * .7) % math.pi; px = x - math.cos(a) * w; pw = math.sin(a) * w * math.pi / n * .84; k = (math.sin(i * 7.3 + j * 3.1 + math.floor((i / n * math.pi + t * .7) / math.pi) * 5 + t * 1.4) + 1) / 2; c.rectangle(px - pw / 2, yy - r * .080, pw, r * .160); fillc(c, mix(rgb('8FA6E0'), rgb(('FFFFFF', 'FFE08A', 'FF9FC0', '8CF0E8')[(i * 3 + j) % 4]), k))
    c.restore(); glow(c, x - r * .3, y - r * .35, r * .7, (1, 1, 1), .55)
def dots8(c, t, a=1.0, x0=140, y0=-60, w=2100, h=960, seed=2, col=('FFFFFF', 'FFE08A', 'FF9FC0', '8CF0E8')):
    """The spots of light that a mirror ball throws on the walls."""
    R = random.Random(seed); c.save(); c.set_operator(cairo.OPERATOR_SCREEN)
    for i in range(70): px = x0 + (R.uniform(0, w) + t * 90 * R.choice((.8, 1, 1.2))) % w; py = y0 + R.uniform(0, h); oval(c, px, py, 19, 12, .2); fillc(c, col[i % 4], a * R.uniform(.25, .62))
    c.restore()
def clock8(c, x, y, r, minute, lw=.10, sick=0.0):
    """A plain round clock. minute: of the day."""
    with At(c, x, y, r): disc(c, 0, 0, 1); fs(c, 'FFF6E4', lw); [ln(c, [(.80 * math.sin(i * math.pi / 6), -.80 * math.cos(i * math.pi / 6)), (.68 * math.sin(i * math.pi / 6), -.68 * math.cos(i * math.pi / 6))], .075 if i % 3 == 0 else .045, INK) for i in range(12)]; h, m = minute / 720 * 2 * math.pi, (minute % 60) / 60 * 2 * math.pi; ln(c, [(0, 0), (.46 * math.sin(h), -.46 * math.cos(h))], .12, INK); ln(c, [(0, 0), (.68 * math.sin(m), -.68 * math.cos(m))], .075, INK); disc(c, 0, 0, .08); fl8(c, 'E23B3B')
def cal8(c, x, y, s, month, day=None, done=0, rot=0.0, flip=0.0, lw=.022, n=30):
    """A tear-off calendar. done: how many days are crossed out."""
    with At(c, x, y, s, rot):
        rr(c, -.40, -.50, .80, 1.0, .03); fs(c, 'FFFBF0', lw); c.save(); rr(c, -.40, -.50, .80, 1.0, .03); c.clip(); c.rectangle(-.5, -.5, 1, .25); fl8(c, 'E23B3B'); c.restore(); rr(c, -.40, -.50, .80, 1.0, .03); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); text(c, month, 0, -.315, .19 if len(month) < 5 else .155, PAPER)
        if day: text(c, str(day), 0, .30, .56, INK)
        else:
            for i in range(n):
                px, py = -.31 + .103 * (i % 7), -.16 + .135 * (i // 7); rr(c, px - .036, py - .036, .072, .072, .012); fl8(c, 'D5DDE8')
                if i < done: ln(c, [(px - .034, py - .034), (px + .034, py + .034)], .016, 'E23B3B'); ln(c, [(px + .034, py - .034), (px - .034, py + .034)], .016, 'E23B3B')
        if flip > .01: a = clamp(flip); c.save(); c.translate(0, -.5); c.rotate(-.5 * a); c.translate(.1 * a, a * a * 1.4); rr(c, -.40, 0, .80, 1.0, .03); fs(c, 'FFFBF0', lw); c.restore()
def freezer8(c, x, y, s=1.0, open_=0.0, who=None, lw=11, word=True):
    """A chest freezer, 270 wide. open_: the lid; who(c): somebody or something in it (drawn behind the front)."""
    with At(c, x, y, s):
        a = -1.25 * open_; c.save(); c.translate(-128, -196); c.rotate(a); rr(c, -8, -26, 272, 34, 12); fs(c, 'F4F8FF', lw); c.restore()
        if open_ > .05: c.rectangle(-126, -202, 252, 30); fl8(c, '27356F'); glow(c, 0, -210, 260, rgb('BFE6FF'), .6 * open_)
        if who: who(c)
        rr(c, -132, -190, 264, 176, 16); fs(c, 'E6EFFA', lw); rr(c, -112, -170, 224, 130, 10); c.set_source_rgb(*Q('B4C6E0')); c.set_line_width(5); c.stroke(); [(rr(c, k * 96 - 14, -16, 28, 16, 5), fs(c, '5A6284', lw * .7)) for k in (-1, 1)]
        if word: text(c, '0°F', 74, -52, 34, Q('4F8FE0'))
def heater8(c, x, y, s=1.0, on=1.0, t=0.0, lw=11):
    with At(c, x, y, s):
        ink = inkk(); ln(c, [(0, -250), (0, -900)], 46, ink, 1, 1); ln(c, [(0, -250), (0, -900)], 26, '5B6688'); [(rr(c, k * 50 - 9, -22, 18, 26, 5), fs(c, '3C4468', lw * .7)) for k in (-1, 1)]; rr(c, -78, -260, 156, 242, 30); fs(c, '3C4468', lw); rr(c, -54, -170, 108, 120, 16); fs(c, mix(rgb('1C2036'), rgb('FF6A2E'), on * (.8 + .2 * flick(t))), lw * .8, 1)
        if on > .05: [flame(c, k * 24, -56, 62 + 12 * math.sin(t * 7 + k), t, .95 * on, k * 2) for k in (-1, 0, 1)]
        [ln(c, [(-50 + 25 * i, -170), (-50 + 25 * i, -50)], 8, ink, 1, 1) for i in range(1, 4)]; [ln(c, [(-46, -232 + 17 * i), (46, -232 + 17 * i)], 7, '232A4C') for i in range(3)]
def bed8(c, x, y, who='him', s=1.0, sleeper=None, t=0.0, roll=0.0, lw=11, empty=True, quilt=None):
    """A bed on wheels, 470 wide, pillow on the left. x, y: middle, on the floor. sleeper(c): drawn between mattress and quilt, (0, 0) is the pillow end of the mattress top."""
    W_ = WALL[who]
    with At(c, x, y, s):
        ink = inkk()
        for k in (-1, 1): c.save(); c.translate(k * 196, -18); disc(c, 0, 0, 18); fs(c, '5B6688', lw * .7); c.rotate(roll); ln(c, [(-9, 0), (9, 0)], 5, 'E8EEFA'); c.restore()
        rr(c, -240, -150, 26, 128, 9); fs(c, W_['desk'], lw); rr(c, -240, -220, 26, 90, 9); fs(c, W_['desk'], lw); rr(c, 216, -170, 26, 148, 9); fs(c, W_['desk'], lw); rr(c, -226, -76, 452, 34, 9); fs(c, W_['desk'], lw); rr(c, -220, -122, 440, 52, 22); fs(c, 'F4F0E6', lw)
        if sleeper: c.save(); c.translate(-200, -122); sleeper(c); c.restore()
        elif empty:
            rr(c, -212, -162, 120, 56, 24); fs(c, 'FFFFFF', lw); sv(c, 'M-60 -118 C-40 -150 60 -146 120 -142 C180 -140 226 -140 230 -112 L232 -60 C150 -48 20 -50 -70 -62 C-84 -84 -80 -104 -60 -118 Z'); fs(c, quilt or W_['quilt'], lw); [(rr(c, -30 + 62 * i, -112, 34, 34, 6), fl8(c, W_['q2'], .9)) for i in range(4)]
def door8(c, x, y, who='him', open_=0.0, t=0.0, lw=12, out=None, win=None, frost=0.0):
    """The round-topped door, 250 wide and 470 high. out(c): what is outside, drawn where it stands open (0, 0 is the middle of the sill)."""
    W_ = WALL[who]
    with At(c, x, y):
        def hole(): sv(c, 'M-118 0 L-118 -330 C-118 -420 -66 -468 0 -468 C66 -468 118 -420 118 -330 L118 0 Z')
        sv(c, 'M-146 6 L-146 -332 C-146 -440 -84 -498 0 -498 C84 -498 146 -440 146 -332 L146 6 Z'); fs(c, 'FFF1DC', lw)
        if open_ > .01: c.save(); hole(); c.clip(); c.set_source_rgb(.01, .02, .07); c.paint(); out(c) if out else None; c.restore(); hole(); c.set_source_rgb(*inkk()); c.set_line_width(lw * .8); c.stroke()
        k = 1 - .86 * open_; c.save(); c.translate(118, 0); c.scale(k, 1); c.translate(-118, 0); hole(); fs(c, W_['door'], lw); sv(c, 'M-92 -20 L-92 -330 C-92 -400 -50 -442 0 -442 C50 -442 92 -400 92 -330 L92 -20 Z'); c.set_source_rgba(*inkk(), .35); c.set_line_width(6); c.stroke(); disc(c, 0, -330, 46); fs(c, mix(Q('24305E'), rgb(win), .9) if win else '24305E', lw * .8); rr(c, -98, -190, 46, 18, 8); fs(c, 'FFD97A', lw * .6); c.restore()
        if frost > .02: [(sv(c, f'M{-112 + 30 * i} -2 L{-96 + 30 * i} {-20 - 14 * (i % 3)} L{-80 + 30 * i} -2 Z'), fl8(c, 'E9F6FF', frost)) for i in range(7)]

def window8(c, view=None, frost=0.0, curtain=0.0, who='him', lw=14, leak=0.0, t=0.0):
    """The round window. view(c): what is outside, (0, 0) is its middle, 150 its radius. curtain: 0 open, 1 shut; leak: light that comes in round the curtain."""
    with At(c, WINX, WINY):
        disc(c, 0, 0, WINR + 26); fs(c, 'FFF1DC', lw); c.save(); disc(c, 0, 0, WINR); c.clip(); c.set_source_rgb(.02, .03, .10); c.paint(); view(c) if view else None
        if frost > .01:
            R = random.Random(5); g = cairo.RadialGradient(0, 0, WINR * (1.02 - .95 * frost), 0, 0, WINR); g.add_color_stop_rgba(0, .90, .96, 1, 0); g.add_color_stop_rgba(1, .90, .96, 1, .92); c.set_source(g); c.paint()
            for i in range(26):
                a = R.uniform(0, 6.28); L_ = WINR * (.25 + .75 * R.random()) * frost; x0, y0 = WINR * math.cos(a), WINR * math.sin(a); a2 = a + math.pi + R.uniform(-.5, .5); x1, y1 = x0 + L_ * math.cos(a2), y0 + L_ * math.sin(a2); line(c, [(x0, y0), (x1, y1)], 3, (1, 1, 1), .8)
                for q in (.4, .65): px, py = lerp(x0, x1, q), lerp(y0, y1, q); [line(c, [(px, py), (px + L_ * .22 * math.cos(a2 + s * .8), py + L_ * .22 * math.sin(a2 + s * .8))], 2, (1, 1, 1), .7) for s in (-1, 1)]
        c.restore(); disc(c, 0, 0, WINR); c.set_source_rgb(*inkk()); c.set_line_width(lw * .8); c.stroke(); ln(c, [(-WINR, 0), (WINR, 0)], 13, inkk(), 1, 1); ln(c, [(0, -WINR), (0, WINR)], 13, inkk(), 1, 1); ln(c, [(-WINR + 4, 0), (WINR - 4, 0)], 5, 'FFF1DC'); ln(c, [(0, -WINR + 4), (0, WINR - 4)], 5, 'FFF1DC')
        if curtain is not None:
            ln(c, [(-230, -206), (230, -206)], 14, inkk(), 1, 1); ln(c, [(-230, -206), (230, -206)], 6, 'D9A066')
            for s in (-1, 1):
                w = lerp(64, 236, curtain); x0, x1 = s * 224, s * (224 - w)
                if curtain > .9 and leak > .02 and s == 1: glow(c, 0, -10, 330, rgb('FFD25A'), .8 * leak)
                n = 5; c.new_path(); c.move_to(x0, -200); c.line_to(x1, -200); wv = 5 * math.sin(t * 1.5 + s); c.curve_to(x1 + s * 10 + wv, -60, x1 - s * 8 + wv, 90, x1 + s * 6 + wv, 214); [c.line_to(lerp(x1, x0, i / n) + wv, 214 + (12 if i % 2 else 0)) for i in range(1, n)]; c.line_to(x0, 214); c.close_path(); fs(c, 'C0407A' if who == 'june' else '2BB5A8', lw * .8)
                [ln(c, [(lerp(x1, x0, (i + .5) / n), -196), (lerp(x1, x0, (i + .5) / n) + wv, 206)], 5, '8E2A5C' if who == 'june' else '1C7F78') for i in range(n)]
            if curtain > .9 and leak > .02: line(c, [(0, -198), (3, 212)], 8, rgb('FFF0B0'), leak); [line(c, [(s * 222, -196), (s * 224, 212)], 7, rgb('FFF0B0'), .9 * leak) for s in (-1, 1)]; line(c, [(-220, 222), (220, 222)], 9, rgb('FFF0B0'), .8 * leak)
def dome8(c, k=1.0, dy=0):
    """The outline of the room."""
    c.new_path(); c.save(); c.translate(1200, 896 + dy); c.scale(1226 * k, 972 * k); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.line_to(1200 + 1226 * k, CUT8); c.line_to(1200 - 1226 * k, CUT8); c.close_path()
def shell8(c, who='him', a=1.0):
    """The wall of the hut, cut through."""
    c.push_group(); dome8(c, 1.036); c.set_fill_rule(cairo.FILL_RULE_WINDING); fs(c, WALL[who]['out'], 14); dome8(c); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER); dome8(c); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def walls8(c, who='him'):
    P = WALL[who]; c.set_source_rgb(*Q(P['a'])); c.paint(); cx, cy, rx, ry = 1200, 896, 1226, 972
    for i, k in enumerate((-.92, -.70, -.44, -.15, .15, .44, .70, .92)):
        pts = [(cx + k * rx * math.sqrt(max(0, 1 - ((y - cy) / ry) ** 2)), y) for y in range(-76, 900, 60)]
        if i % 2 == 0 and i < 7: k2 = (-.92, -.70, -.44, -.15, .15, .44, .70, .92)[i + 1]; q = [(cx + k2 * rx * math.sqrt(max(0, 1 - ((y - cy) / ry) ** 2)), y) for y in range(-76, 900, 60)]; poly(c, pts + q[::-1]); fl8(c, P['b'])
    for k in (-.92, -.70, -.44, -.15, .15, .44, .70, .92): pts = [(cx + k * rx * math.sqrt(max(0, 1 - ((y - cy) / ry) ** 2)), y) for y in range(-76, 900, 40)]; ln(c, pts, 13, P['rib']); ln(c, [(x - 4, y) for x, y in pts], 3, P['line'], .7)
    ln(c, [(-60, 560), (2460, 560)], 9, P['rib'], .55)
def floor8(c, who='him'):
    P = WALL[who]; c.rectangle(-100, 838, 2600, 140); fl8(c, P['floor']); [ln(c, [(x, 838), (x + (x - 1200) * .10, 926)], 5, P['floor2'], .9) for x in range(-60, 2500, 118)]; ln(c, [(-100, 838), (2500, 838)], 12, inkk(), 1, 1); c.rectangle(-100, 926, 2600, 40); fl8(c, P['floor2']); ln(c, [(-100, 926), (2500, 926)], 8, inkk(), 1, 1)
def desk8(c, who='him'):
    P = WALL[who]; ink = inkk(); [(rr(c, x, DESK8 + 20, 30, 236, 6), fs(c, mix(rgb(P['desk']), INK, .12), 10)) for x in (756, 1330)]; rr(c, 724, DESK8, 668, 32, 10); fs(c, P['desk'], 11); rr(c, 1120, DESK8 + 34, 190, 62, 8); fs(c, mix(rgb(P['desk']), INK, .06), 9); disc(c, 1215, DESK8 + 65, 9); fs(c, 'FFD97A', 5)

def room8(c, t, who='him', view=None, frost=0.0, curtain=None, leak=0.0, lamp=1.0, lampsw=0.0, ball=0.0, clock_=420, cal=('JUN', None, 0), bed=BEDL, sleeper=None, roll=0.0, grow=0.0, fd=0.0, tie=False, droop=0.0, vol=.8, radio_on=1.0, talk=0.0, mic=True,
          freezer=0.0, infreezer=None, heat=1.0, door=0.0, dout=None, doorwin=None, back=None, mid=None, front=None, dark=0.0, holes=(), tint=(.02, .025, .11), sunbeam=0.0, sunx=0.0, shell=True, clip=True, wallextra=None, toaster=True, web=0.0, fglow=0.0, lampw=1.0, warm=1.0, dfrost=0.0, showbed=True, canr=0.0, flower=True, sill=None):
    """The whole room. back(c): actors behind the desk line, mid(c): in front of the desk and behind the bed, front(c): in front of everything. dark 0..1 with holes = light sources of their own; the lamp makes its own hole. fd: where the flower looks; tie: the ribbon runs to the knob."""
    if clip: c.save(); dome8(c); c.clip()
    walls8(c, who); window8(c, view, frost, curtain, who, leak=leak, t=t)
    if sill: sill(c)
    if clock_ is not None and clock_ >= 0: clock8(c, 1094, 300, 74, clock_)
    if cal: cal8(c, 1530, 360, 190, cal[0], cal[1], cal[2])
    if wallextra: wallextra(c)
    lamp8(c, *LAMP8, 1.0, lamp, lampsw, ball, t); floor8(c, who); door8(c, DOOR8, 884, who, door, t, out=dout, win=doorwin, frost=dfrost); heater8(c, HEAT8, 884, 1.0, heat, t); freezer8(c, FREEZE8, 884, 1.0, freezer, infreezer)
    if toaster: rr(c, 1486, 640, 92, 52, 14); fs(c, 'C9D3EC', 8) if freezer < .05 else None
    if back: back(c)
    desk8(c, who); radio8(c, RADX, DESK8, RADS, t, who, vol, radio_on, talk, web=web, ring=tie)
    if flower: flower8(c, CANX, DESK8 + 2, 440, grow, fd, t, tie=TIE8 if tie else None, droop=droop, glow_=fglow, ribbon=canr) if grow > 0 else None
    if mic: mic8(c, 1322, DESK8 - 30, 62, .1, (RADX + 120, DESK8 - 24))
    def beam_(k):          # the sun comes in through the window: behind people, and a little of it on them
        dx = sunx; c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(WINX, WINY, WINX + 900 + dx, 900); g.add_color_stop_rgba(0, 1, .93, .55, .60 * sunbeam * k); g.add_color_stop_rgba(1, 1, .88, .45, .05 * sunbeam * k); c.set_source(g); poly(c, [(WINX - 60, WINY - 140), (WINX + 90, WINY - 120), (WINX + 1180 + dx, 930), (WINX + 420 + dx, 930)]); c.fill(); c.restore()
    if sunbeam > .01: beam_(1.0)
    if mid: mid(c)
    if showbed: bed8(c, bed, 906, who, sleeper=sleeper, t=t, roll=roll)
    if front: front(c)
    if sunbeam > .01: beam_(.16)
    if dark > .01:
        H_ = [(LAMP8[0], LAMP8[1] + 40, 1180 * lampw, .92, .90 * lamp)] if lamp > .02 else []
        if radio_on > .02: H_.append((RADX + 40, DESK8 - 140, 250, .9, .45 * radio_on))
        if heat > .02: H_.append((HEAT8, 790, 330 + 14 * math.sin(t * 7), .95, .75 * heat))
        night(c, dark, H_ + list(holes), tint)
        if lamp > .02: screen(c, LAMP8[0], LAMP8[1] + 40, 1150, 'FFB45A', .20 * lamp * warm)
        if heat > .02: screen(c, HEAT8, 800, 420, 'FF7A2E', .26 * heat * warm)
    if ball > .5: dots8(c, t, ball)
    if clip: c.restore()
    if shell: shell8(c, who)

# ---------------- both ends at once ----------------
def twin8(c, t, top, bottom, k=.5, x=1200, line_=540, band=34, x2=None, planet=True, z=1.0, label=0.0, rot=0.0):
    """Two worlds, feet to feet. top(c) and bottom(c) draw in room coordinates (sky, ground and room); the lower one hangs upside down. k: size; x, x2: which place of each room is in the middle; band: how thick the planet is."""
    x2 = x if x2 is None else x2; c.save(); c.translate(960, line_); c.rotate(rot); c.scale(z, z)
    for fn, ang, xx in ((top, 0, x), (bottom, math.pi, x2)):
        c.save(); c.rotate(ang); c.rectangle(-2400, -1600, 4800, 1600 - band / 2); c.clip(); c.translate(0, -band / 2); c.scale(k, k); c.translate(-xx, -CUT8 - 20); fn(c); c.restore()
    if planet:
        c.rectangle(-2400, -band / 2, 4800, band); g = cairo.LinearGradient(0, -band / 2, 0, band / 2); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '8FC4F0'), (.18, '3C5A9A'), (.36, '3A2A5E'), (.5, 'FF8A3C'), (.64, '3A2A5E'), (.82, '2A86B0'), (1, 'A6E0EE'))]; c.set_source(g); c.fill(); [line(c, [(-2400, s * band / 2), (2400, s * band / 2)], 7, INK) for s in (-1, 1)]
    if label > .02: pass
    c.restore()
def outside8(c, tod, t, kind='s', sun=None, hz=838, turn=0.0, aur=0.0, x0=-1400, **k):
    """Sky and ground round a room in room coordinates (much wider than the picture)."""
    c.save(); c.translate(1200, hz); c.scale(1.9, 1.9); c.translate(-960, -640); plain8(c, tod, 640, t, sun, kind=kind, turn=turn, aur=aur, **k); c.restore()
def knock8(c, x, y, s, u, col=PAPER, face=1):
    """Two short strokes and the word: a knock. u: seconds since the first one."""
    for i, q in enumerate((0.0, .30)):
        v = u - q
        if 0 <= v < .42:
            a = 1 - v / .42
            for j in range(5): b = math.pi * (1.12 + .19 * j); r0, r1 = s * (.35 + .7 * v), s * (.62 + 1.0 * v); line(c, [(x + r0 * math.cos(b), y + r0 * math.sin(b)), (x + r1 * math.cos(b), y + r1 * math.sin(b))], s * .085, col, a)
