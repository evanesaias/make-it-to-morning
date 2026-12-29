"""Long 9, part 2: night one (the cow) and night two (the trout)."""
from L9_a import *

# ---------------- the chapter cards: always the same camera over the town, every night with fewer roofs ----------------
CARDCAM = ((-470, -760, 470), (70, -10, 0), 40)
def card9(c, n, t, u, d, tod, say, extra=()):
    fl = 0
    with light_(tod): cam = mixcam(CARDCAM, ((-430, -700, 430), (76, -10, 0), 40), ease(u / max(d, 5))); town9(c, cam, lev9(t), tod, t, church=churchup(t), lit=.22 if n == 1 else 0, extras=[(None, HOME9[0], HOME9[1], 17.5, lambda c, x, y, k: (glow(c, x, y - 6, 34, SUN_L, .9), None))] if n == 1 and t > 1e9 else extra)
    if n < 3: storm9(c, t, .42)
    g = cairo.LinearGradient(0, 0, 900, 0); g.add_color_stop_rgba(0, .02, .02, .07, .78); g.add_color_stop_rgba(1, .02, .02, .07, 0); c.set_source(g); c.paint(); k = popt(u, .06, .24, 1.5); a = ease(u / .3)
    dusty(c, lambda c: (c.translate(330, 330), c.scale(max(.02, k), max(.02, k)), cl(c, [(-190, -190), (190, -190), (190, 190), (-190, 190), (-190, -190)], 13, CHALK), c.scale(150, 150), DRAW9[n - 1](c, t, clamp((u - .15) / .75), .06)), 1, 4)
    with At(c, 330, 640, max(.02, k)): text(c, 'NIGHT', 0, -20, 96, PAPER, stroke=14, track=4); g = cairo.LinearGradient(0, -10, 0, 210); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]; text(c, str(n), 0, 200, 270, source=g, stroke=20)
    q = popt(t, say, .24, 1.6); m = count9(t); wn = tw(str(m), 150); w = wn + tw('ROOFS', 64) + 230
    with At(c, W - 80 - w / 2, 860 - 60, max(.0001, q)): rr(c, -w / 2, -92, w, 184, 60); c.set_source_rgba(*INK, .86); c.fill(); housechip9(c, -w / 2 + 92, -2, 90, SUN if m > 9 else EMBER); text(c, str(m), -w / 2 + 158, 52, 150, PAPER, align='l'); text(c, 'ROOFS' if m != 1 else 'ROOF', -w / 2 + 158 + wn + 22, 50, 64, SUN, align='l')
    vignette(c, .35); fade_in(c, u, .14)

# ---------------- night one ----------------
def card1(c, t, u, d): card9(c, 1, t, u, d, 'rain9', S0('n1a') + .55)
def b_slide(c, t, u, d):
    s = A('n1a', 16) - .1; k = clamp((t - s) / 1.15); sh = 14 * math.sin(math.pi * k) + 5 * clamp((t - s - 1.1) / .1) * math.exp(-max(0, t - s - 1.1) / .3)
    with light_('rain9', .66), Look(c, 960 + sh * noise(t * 5), 560 + sh * noise(t * 5, 3), eas(u, d, 1.05, 1.16), box=(0, 0, W, H)): gap9(c, t, 'rain9', k)
    storm9(c, t, .5); vignette(c, .4)
def b_tub(c, t, u, d):
    p = clamp((t - (A('n1b', len(L['n1b'].words) - 2) - .45)) / .42); lv = .02 + .42 * ease((t - A('n1b', len(L['n1b'].words) - 2)) / 1.2)
    with Look(c, 960, 560, eas(u, d, 1.02, 1.12)): tub9(c, t, lv if p >= 1 else .02, p)
    q1, q2 = A('n1b', 0), A('n1b', 5); label9(c, 'THE VALLEY', 960, 392, 54, popt(t, A('n1b', 1), .22) * (1 - ease((t - S1('n1b') + .3) / .2)), SUN); label9(c, 'THE RIVER', 1590, 250, 54, popt(t, A('n1b', 5), .22) * (1 - ease((t - S1('n1b') + .3) / .2)), rgb('8FD0FF')); vignette(c, .3)
def phone9(c, x, y, s, rot, t, scr):
    with At(c, x, y, s, rot): rr(c, -.52, -1.0, 1.04, 2.0, .15); fs(c, '23263E', .05); c.save(); rr(c, -.46, -.90, .92, 1.80, .09); c.clip(); scr(c); c.restore(); rr(c, -.46, -.90, .92, 1.80, .09); c.set_source_rgb(*inkk()); c.set_line_width(.03); c.stroke()
def b_phone(c, t, u, d):
    b = .5 + .5 * math.sin(t * 22); sh = 9 * math.sin(t * 60) * (1 if (t * 2.2) % 1 < .6 else .2)
    with light_('rain9'): farview9(c, t, 'rain9', eye=(-330, -150, 14), to=(100, -100, 16), level=2.4, lit=.3, dim=.35)
    def scr(c):
        c.set_source_rgb(*mix(rgb('B01E2A'), rgb('F2483A'), b)); c.paint(); poly(c, [(0, -.68), (.26, -.24), (-.26, -.24)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, .045, INK); text(c, '!', 0, -.29, .34, INK); text(c, 'FLASH FLOOD', 0, .00, .135, PAPER); text(c, 'GET TO', 0, .26, .19, SUN); text(c, 'HIGH GROUND', 0, .43, .128, PAPER); text(c, 'NOW', 0, .72, .30, SUN)
    screen(c, 960, 470, 900, 'FF4A3A', .30 + .25 * b); phone9(c, 960 + sh, 500, 430, .03 * math.sin(t * 40), t, scr)
    with light_('rain9', .8): line(c, [(1330, 1200), (1300 + sh, 860)], 210, inkk()); line(c, [(1330, 1200), (1300 + sh, 860)], 165, Q(TEAL)); disc(c, 1276 + sh, 800, 108); fs(c, EMBER, 20); [(line(c, [(1230 + sh, 740 + dy), (1176 + sh, 716 + dy)], 72, inkk()), line(c, [(1230 + sh, 740 + dy), (1176 + sh, 716 + dy)], 44, Q(EMBER))) for dy in (0, 62)]
    storm9(c, t, .4); vignette(c, .4)
def b_road(c, t, u, d):
    """He drives to the end of the street, and there is no street."""
    q = A('n1c', len(L['n1c'].words) - 4) - .05; x = eas(u, 1.9, -260, 640); back = t > q; v = t - q; wy = 800; f = 1 if not back or v < .32 else -1
    if back and v > .32: x -= 1500 * ease((v - .32) / 1.6) ** 1.3
    with light_('rain9'), Look(c, eas(u, 2.4, 860, 960), 560, 1.05, box=(0, 0, W, H)):
        farview9(c, t, 'rain9', eye=(-560, -360, 16), to=(-400, 100, 15), level=1.2, lit=.25, hz=520); c.new_path(); c.move_to(-60, 760); c.line_to(700, 760); c.curve_to(960, 766, 1300, 900, 1980, 1080); c.line_to(1980, 1140); c.line_to(-60, 1140); c.close_path(); fs(c, OC['rain9']['road'], 10); [line(c, [(p, 792), (p + 90, 792)], 9, Q('FFE07A'), .8) for p in (60, 240, 420)]; [line(c, [(1010 + 260 * i, 838 + 66 * i), (1090 + 260 * i, 860 + 68 * i)], 9, Q('FFE07A'), .5) for i in range(3)]
        line(c, [(1180, 900), (1180, 560)], 18, inkk()); line(c, [(1180, 900), (1180, 560)], 8, Q('A9B4C6')); poly(c, [(1180 + 86 * math.cos(math.pi / 8 + i * math.pi / 4), 520 + 86 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]); fs(c, 'D9434A', 10); text(c, 'STOP', 1180, 539, 54, PAPER); flat_house9(c, 1560, 960, 420, 2, 'rain9'); flat_tree9(c, 1840, 1000, 420, 0, Q('3A6A4A'))
        sq = 1 - .5 * math.sin(math.pi * clamp(v / .64)) if back and v < .64 else 1
        with At(c, x, 0, 1, 0, 1): c.save(); c.scale(f * sq, 1); car(c, 0, 772 + (4 * math.sin(t * 30) if not 1.9 < u < q - (t - u) else 0), 620, lights=1, cabin=.35, cover=0, t=t, body=rgb('FFC83A'), driver=dict(mood='shock' if u > 1.6 else 'calm', look=(.5, .2)), beam=True, antenna=False, shade=.25); c.restore()
        sea9(c, t, 'rain9', wy + 22, 5, x0=880)
        if u > 1.9 and not back: [text(c, '?', 1330 + 170 * i, 900 + 40 * i, 130 * popt(u, 2.2 + .22 * i, .2, 2) + .01, PAPER, stroke=14) for i in range(3)]
        if back: label9(c, 'TURN AROUND', 1180, 700, 58, popt(v, .1, .2), INK, SUN)
    storm9(c, t, .5); vignette(c, .45)
def b_door(c, t, u, d):
    """Next door. She comes, and so does her chair."""
    q = A('n1d', 6) - .1
    if t < q:
        with light_('rain9', .72), Look(c, 640, 560, eas(u, d, 1.35, 1.45), box=(0, 0, W, H)):
            porch9(c, t, 'rain9', chair=False, lit=1); o = ease((t - A('n1d', 4) + .1) / .3); (rr(c, 330, 330, 220, 480, 10), fs(c, 'FFD98A', 11), bust9(c, 440, 520, 66, 'birdie', t, look=(.7, 0), mood='calm', blink=bl(t))) if o > .3 else None
            kn = .5 + .5 * math.sin(t * 22) if t < A('n1d', 4) - .1 else 0; hero(c, 660, 812, 400, facing=-1, hands=((-.22 - .03 * kn, -.02), (.12, .16)), look=(-.8, 0), mood='calm'); screen(c, 440, 560, 420, 'FFC46A', .5 * max(.35, o))
        storm9(c, t, .5); vignette(c, .4); return
    v = t - q; ph = t * 7.5; bob = 9 * abs(math.sin(ph)); x = 520 + 190 * v
    with light_('rain9', .72):
        sky3(c, 'rain9', 600, t); [flat_house9(c, 200 + 470 * i - 40 * v, 700, 380, (3, 6, 1, 8, 2)[i], 'rain9') for i in range(5)]; c.rectangle(-40, 690, W + 80, 500); fillc(c, OC['rain9']['floor']); c.rectangle(-40, 800, W + 80, 90); fs(c, OC['rain9']['road'], 8); [(oval(c, 160 + 310 * i, 850, 90, 9), fl8(c, '6A8AA8', .35)) for i in range(7)]
        y = 850; s = 470; hero(c, x, y, s, feet=((.13 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.13 * math.cos(ph), -.05 * max(0, -math.sin(ph)))), lean=.42, hands=((-.10, -.16), (.05, -.10)), pack=False, mood='cross', look=(.4, .2))
        a = rocker9(c, x - 120, y - 250 - bob, 420, t, -.20 + .02 * math.sin(ph), mood='happy' if False else 'calm', look=(.6, 0), blink=bl(t), hands=((-.24, -.50), (.16, -.86))); hx, hy = x - 120 + 420 * .16 + 60, y - 250 - bob - 420 * .84; line(c, [(hx - 20, hy + 20), (hx + 10, hy - 190)], 15, inkk()); line(c, [(hx - 20, hy + 20), (hx + 10, hy - 190)], 6, Q('A9B4C6')); sv(c, f'M{hx - 250} {hy - 160} C{hx - 200} {hy - 330} {hx + 210} {hy - 330} {hx + 270} {hy - 160} C{hx + 190} {hy - 196} {hx + 110} {hy - 196} {hx + 10} {hy - 164} C{hx - 80} {hy - 196} {hx - 170} {hy - 196} {hx - 250} {hy - 160} Z'); fs(c, 'D9434A', 11)
    storm9(c, t, .55); vignette(c, .4)
def b_up(c, t, u, d):
    """The water is on the stairs. Then the attic, and why not."""
    q1, q2, q3 = A('n1e', 12) - .1, A('n1e', 21) - .1, S1('n1e'); w = lerp(120, 215, ease(u / 3)) if t < q1 else lerp(215, 300, clamp((t - q1) / 5)); ph = u * 8
    def hero_(c):
        if t < q1: k = ease(u / 2.6); x, y = lerp(1010, 1330, k), lerp(900, 640, k); rocker9(c, x - 60, y - 60, 170, t, -.2, empty=True); hero(c, x, y, 250, feet=((.10 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.10 * math.cos(ph), -.05 * max(0, -math.sin(ph)))), hands=((-.08, -.16), (.05, -.14)), lean=.2, mood='scared', pack=False)
        else: hero(c, 1080, 640, 235, mood='scared', look=(-.4, -.9), hands=((-.15, .19), (.12, -.14))); rocker9(c, 1240, 640, 190, t, .03, mood='worry', look=(-.5, -.8))
    def bird_(c):
        if t < q1: k = ease((u + .5) / 2.6); birdie9(c, lerp(1080, 1420, k), lerp(880, 640, k), 190, t, mood='worry', look=(.5, 0))
    def ghost(c):
        k = ease((t - q2) / .4)
        if k > .02: c.push_group(); hero(c, 905, 322, 150, mood='scared', look=(0, .8), hands=((-.2, -.24), (.2, -.24))); birdie9(c, 1015, 322, 125, t, mood='gasp'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.55 * k)
    z = 1.04 if t < q1 else lerp(1.04, 1.72, ease((t - q1) / .5)); y = 560 if t < q1 else lerp(560, 330, ease((t - q1) / .5))
    with light_('rain9', .80), Look(c, 960, y, z, box=(0, -260, W, H)):
        c.save(); c.translate(0, -260); vgrad(c, [(0, OC['rain9']['sky'][0]), (1, OC['rain9']['sky'][0])], 0, 280, W, 280); c.restore(); sky3(c, 'rain9', 800, t); c.rectangle(-60, 800, W + 120, 400); fillc(c, OC['rain9']['sea'][1]); cuthouse9(c, t, 'rain9', w, who=[hero_, bird_, ghost])
        if t > q2:      # what would happen: the water comes through the only way in
            a = ease((t - q2) / 1.3); c.save(); poly(c, [(560, 326), (960, 86), (1360, 326)]); c.clip(); yy = lerp(330, 236, a); c.rectangle(400, yy, 1200, 200); fillc(c, 'D9434A', .50); line(c, [(400, yy), (1500, yy)], 5, PAPER, .8); c.restore()
        if t > q1 + .1: k = popt(t, A('n1e', 13), .2, 2); [line(c, [(960 - 120 * k * q, 210 - 100 * k), (960 + 120 * k * q, 210 + 100 * k)], w_, col) for w_, col in ((56, INK), (32, EMBER)) for q in (1, -1)] if t < q2 - .05 else label9(c, 'NO WAY OUT', 960, 168, 44, popt(t, A('n1e', len(L['n1e'].words) - 11), .2), PAPER, rgb('D9434A'))
    storm9(c, t, .3); vignette(c, .35)
def b_climb(c, t, u, d):
    k = ease(u / 1.4)
    with light_('rain9', .66), Look(c, 960, 520, eas(u, d, 1.12, 1.2), box=(0, 0, W, H)):
        farview9(c, t, 'rain9', level=11.5, lit=.12); roof9(c, t, 'rain9'); poly(c, [(760, 740), (1080, 740), (1110, 930), (730, 930)]); fs(c, 'FFD98A', 13); screen(c, 920, 830, 380, 'FFC46A', .55); y = lerp(1010, 830, k)
        c.save(); c.rectangle(-60, -60, W + 120, 992); c.clip(); birdie9(c, 990, lerp(1120, 960, k), 260, t, mood='calm', look=(-.3, -.6), hands=((-.16, -.20), (.12, .15))); hero(c, 850, y + 20, 320, hands=((-.18, -.18), (.24, -.02)), mood='cross', look=(.2, -.9), lean=-.1, pack=False); c.restore(); rocker9(c, 1260, RY9 + 60, 300, t, .22, empty=True); sea9(c, t, 'rain9', 920)
    storm9(c, t, .55); vignette(c, .45)
MOO1 = S1('n1f') + .28
def b_somebody(c, t, u, d):
    """They look over the ridge. There is somebody."""
    fl = flash9(t, FLASHES); k = ease((u - .9) / .7); x = lerp(700, 1130, k); mo = math.sin(math.pi * clamp((t - MOO1) / 1.0))
    with light_('rain9', .60 + .35 * fl), Look(c, x, 520, lerp(1.25, 1.12, k), box=(0, 0, W, H)):
        farview9(c, t, 'rain9', level=13.2, lit=.12); wash(c, (.7, .85, 1), .25 * fl); up = ease(u / .5)
        birdie9(c, 560, 900 - 60 * up, 270, t, mood='gasp', look=(.9, 0)); hero(c, 390, 920 - 60 * up, 330, mood='shock', look=(.9, -.1)); roof9(c, t, 'rain9', flash=fl); cow9(c, 1290, RY9 + 6, 480, t, look=(-.9, .1), moo=mo, chew=1 - mo, face=-1); chimney9(c, 1690, RY9, 200); sea9(c, t, 'rain9', 900)
        moo9(c, 1000, 330, popt(t, MOO1, .2, 2) * (1 - ease((t - MOO1 - 1.0) / .2)), -.10)
    storm9(c, t, .55, flash=.6 * fl); vignette(c, .45)
def b_questions(c, t, u, d):
    q = A('n1g', 6) - .12
    with light_('rain9', .74):
        farview9(c, t, 'rain9', eye=(-230, -190, 26), level=13.4, lit=.12, dim=.2)
        if t < q:
            with Look(c, 960, 560, 1.04 + .02 * u, box=(0, 0, W, H)): bust(c, 760, 560, 210, t, mood='shock', look=(.8, 0), talk=.4 * abs(math.sin(t * 7)), hands=((-1.7, 1.2), (1.7, 1.3))); [text(c, '?', 1130 + 170 * i, 420 + 60 * (i % 2) - 14 * math.sin(t * 3 + i), 210 * popt(u, .5 + .28 * i, .2, 2) + .01, SUN if i % 2 else PAPER, stroke=20) for i in range(4)]
        else:
            with Look(c, 960, 540, 1.0 + .025 * (t - q)): cowhead9(c, 1010, 480, 330, t, look=(-.6, .1), blink=bl(t, 1)); sv(c, 'M700 1100 C690 940 800 860 1010 860 C1220 860 1330 940 1320 1100 Z') if False else None
    storm9(c, t, .45); vignette(c, .45)
def trio9(c, t, tod, level, him=None, bird=None, cow=None, wy=880, cam=(960, 540, 1.0), lit=.10, flash=0.0, light=None, eye=(-190, -230, 30), hx=470, bx=1290, cx=880, lamp=None, k_=None):
    """The three of them on his roof: he on the left, the cow, and Birdie by the chimney with a rope round her chair."""
    with light_(tod, k_), Look(c, *cam, box=(0, 0, W, H)):
        farview9(c, t, tod, eye=eye, level=level, lit=lit); wash(c, (.7, .85, 1), .25 * flash); roof9(c, t, tod, flash=flash); chimney9(c, 1560, RY9, 200); line(c, sagline((bx + 90, RY9 - 90), (1500, RY9 - 60), 14), 10, inkk()); line(c, sagline((bx + 90, RY9 - 90), (1500, RY9 - 60), 14), 5, Q('E8C98A'))
        cow9(c, cx, RY9 + 6, 430, t, **(cow or {})); rocker9(c, bx, RY9 + 2, 350, t, **(bird or {})); hero(c, hx, RY9 + 6, 340, **(him or {})); (lamp(c) if lamp else None); sea9(c, t, tod, wy)
def b_one(c, t, u, d):
    trio9(c, t, 'rain9', 13.5, him=dict(mood='calm', look=(.7, 0)), bird=dict(mood='sing', talk=talk('b2', t), look=(-.6, 0), rock=.05 * math.sin(t * 2)), cow=dict(look=(.7, .1)), cam=(eas(u, d, 1160, 1190), eas(u, d, 500, 470), eas(u, d, 1.35, 1.62)), k_=.70); storm9(c, t, .45); vignette(c, .45)
def b_laugh(c, t, u, d):
    q = A('n1h', 3) + .25; fl = flash9(t, FLASHES); on = t < q; b = 8 * abs(math.sin(t * 9)) if on else 0; v = max(0, t - q); r = ease((v - .35) / .5)      # they laugh, they stop, they turn to the cow
    trio9(c, t, 'rain9', 13.6, him=dict(mood='laugh' if on else 'shock', talk=.8 * abs(math.sin(t * 9)) if on else 0, look=(.9 * r, 0), up=0) if False else dict(mood='laugh' if on else 'shock', talk=.8 * abs(math.sin(t * 9)) if on else 0, look=(.9 * (r if not on else .6), 0), hands=((-.10, .10), (.10, .10)) if on else None), bird=dict(mood='laugh' if on else 'gasp', talk=.8 * abs(math.sin(t * 8.3)) if on else 0, look=(-.9 * (r if not on else .5), 0), rock=.10 * math.sin(t * 9) if on else 0), cow=dict(look=(0, .1), chew=1 if v < .5 or v > 1.4 else 0), cam=(eas(u, d, 900, 880), 520, eas(u, d, 1.12, 1.3)), flash=fl, k_=.66 + .3 * fl); storm9(c, t, .5, flash=.5 * fl); vignette(c, .45 + .15 * r)
def b_call(c, t, u, d):
    q = A('n1i', 12) - .1; w = A('n1i', len(L['n1i'].words) - 2) - .3
    if t < q:
        with light_('rain9', .74):
            farview9(c, t, 'rain9', eye=(-230, -190, 26), level=13.5, lit=.12, dim=.2); bust(c, 960, 560, 210, t, mood='scared', look=(-.2, -.2), talk=.5 * abs(math.sin(t * 8)) if u < 1.6 else 0, hands=((-1.7, 3.0), (1.06, .35))); phone9(c, 1190, 610, 92, .12, t, lambda c: (c.set_source_rgb(.85, .16, .14), c.paint(), text(c, '911', 0, .14, .46, PAPER))); label9(c, 'YOU ARE NUMBER 406', 960, 200, 60, popt(t, A('n1i', 5), .22), SUN)
        storm9(c, t, .45); vignette(c, .4); return
    on = ease((t - w) / .25); z = eas(t - q, S1('n1i') - q + .5, 0, 1)
    with light_('rain9', .60):
        cam = mixcam(((-330, -330, 44), (-150, -130, 20), 40), ((-380, -400, 62), (-140, -110, 20), 40), z); f = flick(t) * on; town9(c, cam, lev9(t), 'rain9', t, lit=.10, extras=[(None, HOME9[0] + 11, HOME9[1], 17.5, lambda c, x, y, k: (cow9(c, x - 9 * k, y + .6 * k, 11 * k, t, face=-1), rocker9(c, x + 7 * k, y + .6 * k, 8 * k, t, .04), hero(c, x - 24 * k, y + .6 * k, 8.4 * k, hands=((-.15, .19), (.10, -.24))), line(c, [(x - 26 * k, y), (x - 26 * k, y - 12 * k)], .5 * k, inkk()), screen(c, x - 26 * k, y - 13 * k, 34 * k, 'FFB03C', .85 * f), screen(c, x - 26 * k, y - 13 * k, 110 * k, 'FF9A3C', .30 * f), lantern(c, x - 26 * k, y - 12 * k, 3.6 * k, on)))])
        for i, (hx, hy, hz) in enumerate(((60, 210, 30), (-350, 205, 18), (-60, 355, 28), (-480, 300, 26), (180, 300, 27))):      # other people, other lights
            px, py, k = cam.pt(hx, hy, hz); a = ease((t - w - .5 - .2 * i) / .3) * (.6 + .4 * math.sin(t * 5 + i * 2)); (screen(c, px, py, 60, 'FFE9A8', a), disc(c, px, py, 4), fillc(c, SUN_L, a)) if k > 0 else None
    storm9(c, t, .5); vignette(c, .45)
def b_toad(c, t, u, d):
    q = A('n1j', 9); r = S0('b3'); w = math.sin(t * 12) if q < t < r - .1 else 0; sing = t < A('n1j', 12)
    trio9(c, t, 'rain9', 13.8, him=dict(mood='smug' if t > q else 'calm', look=(.8, 0), hands=((-.15, .19), (.17, -.16 + .03 * w)) if t > q - .1 else None, talk=.5 * abs(math.sin(t * 9)) if A('n1j', 13) < t < r - .2 else 0), bird=dict(mood='sing' if sing else 'calm', talk=abs(math.sin(t * 7)) * .8 if sing else talk('b3', t), look=(-.7, 0) if sing else (-.9, 0), rock=.05 * math.sin(t * 2), blink=bl(t)), cow=dict(look=(.6, 0) if sing else (-.5, 0), lid=.7 if sing else .46), cam=(eas(u, d, 900, 880), 500, eas(u, d, 1.16, 1.24)), k_=.70, hx=560, lamp=lambda c: lamp9(c, 400, RY9 - 60, 92, t))
    k = popt(t, A('n1j', 13) - .05, .25, 1.6)
    if k > .02:
        with At(c, 712, 190, .84 * k): sv(c, 'M-190 0 C-210 -110 -90 -150 0 -130 C100 -160 220 -100 190 0 C220 100 90 150 0 126 C-90 150 -210 100 -190 0 Z'); fill_stroke(c, PAPER, 11, INK); disc(c, -120, 160, 22); fill_stroke(c, PAPER, 9, INK); disc(c, -150, 200, 12); fill_stroke(c, PAPER, 8, INK); toad9(c, 0, 108, 214, .04 * math.sin(t * 4), t, base=False, wave=.2 * math.sin(t * 6))
    storm9(c, t, .42); vignette(c, .42); fade_out(c, u, d, .3)

# ---------------- night two ----------------
def card2(c, t, u, d): card9(c, 2, t, u, d, 'wet9', A('n2a', 4) - .2)
HATS9 = lambda t: 'fire' if t < A('n2b', 11) - .1 else 'mayor' if t < A('n2b', 14) - .1 else 'barber' if t < A('n2b', 16) + .1 else ('fire', 'mayor', 'barber')[int((t - A('n2b', 16)) * 3.2) % 3]
def tankride9(c, t, x, y, s, tilt=0.0, him=True, bird=True, cow=True, todd=True, vests=False, hat='fire', toddk=None, cowk=None, birdk=None, himk=None, paddle=True, label=True):
    """Everybody in the cattle tank."""
    def inside(c):
        if cow: cow9(c, .13, .30, .52, t, vests=4 if vests else 0, **(cowk or {}))
        if bird: birdie9(c, -.13, .26, .34, t, vest=vests, **(birdk or {}))
        if todd: a = .30 * math.sin(t * 3.4); todd9(c, -.33, .24, .54, t, hat=hat, hands=((-.18, .06 + .05 * a), (.10, -.02 + .05 * a)), lean=.08 * a, vest=vests, **(toddk or {}))
        if him: hero(c, .38, .24, .40, **{'pack': not vests, **(himk or {})}); (rr(c, .325, .02, .11, .12, .02), fs(c, 'FF7A2E', .010), c.rectangle(.327, .06, .106, .016), fl8(c, 'FFF3B8')) if vests else None
    tank9(c, x, y, s, t, tilt, inside, label=label)
    if todd and paddle: a = .30 * math.sin(t * 3.4); paddle9(c, x - .50 * s, y + .0 * s, s * .62, .30 + a)
def c_todd(c, t, u, d):
    k = ease(u / 1.4); hat = HATS9(t); q = A('n2b', 9)
    with light_('wet9', .74):
        farview9(c, t, 'wet9', eye=(-250, -230, 28), to=(40, 40, 22), level=21, lit=0, hz=470)
        with Look(c, eas(u, d, 960, 930), 560, eas(u, d, 1.05, 1.28), box=(0, 0, W, H)):
            y = 760 + 9 * math.sin(t * 1.7); a = .30 * math.sin(t * 3.4); x = lerp(1500, 940, k); sea9(c, t, 'wet9', 700, 7); tank9(c, x, y, 640, t, .02 * math.sin(t * 1.3), lambda c: todd9(c, 0, .26, .80, t, hat=hat, hands=((-.20, .05 + .05 * a), (.13, -.03 + .05 * a)) if t < q else ((-.17, .12), (.15, -.20)), look=(-.3, 0), mood='happy' if t > q else 'calm'), label=.025); paddle9(c, x - 210, y - 20, 420, .30 + a) if t < q else None; sea9(c, t + 3, 'wet9', 930, 9)
            v = min([t - A('n2b', i) + .1 for i in (11, 14) if t >= A('n2b', i) - .1] or [9]); [(line(c, [(x + 190 * math.cos(b), y - 520 + 150 * math.sin(b)), (x + 240 * math.cos(b), y - 520 + 200 * math.sin(b))], 10, SUN, 1 - v / .3)) for b in [i * math.pi / 5 for i in range(10)]] if v < .3 else None
            for i, (w_, s_) in enumerate(((5, 'FIRE DEPARTMENT'), (11, 'MAYOR'), (14, 'BARBER'))): kk = popt(t, A('n2b', 3 if i == 0 else w_), .22) ; label9(c, s_, 1400, 330 + 104 * i, 52, kk, SUN if (hat == ('fire', 'mayor', 'barber')[i]) else PAPER)
    storm9(c, t, .34); vignette(c, .4)
def c_tank(c, t, u, d):
    with light_('wet9', .66): cam = mixcam(((-330, -350, 120), (-150, -120, 14), 42), ((-300, -300, 92), (-160, -130, 14), 42), ease(u / d)); x = lerp(-60, -154, ease(u / d)); town9(c, cam, 21, 'wet9', t, extras=[(None, x, -196, 21, lambda c, sx, sy, k: (oval(c, sx, sy + 1.2 * k, 9 * k, 1.6 * k), fillc(c, (0, 0, 0), .3), tank9(c, sx, sy - 2.4 * k, 14 * k, t, .03 * math.sin(t * 2), lambda c: todd9(c, 0, .26, .80, t, hands=((-.20, .05), (.13, -.03)))), paddle9(c, sx - 5 * k, sy - 4 * k, 10 * k, .3 + .3 * math.sin(t * 3.4))))])
    sx, sy, k = cam.pt(x, -196, 21); q = A('n2c', len(L['n2c'].words) - 2) - .05; label9(c, 'CATTLE TANK', sx - 270, sy - 200, 64, popt(t, q, .22), SUN); line(c, [(sx - 150, sy - 160), (sx - 50, sy - 74)], 8, PAPER, clamp((t - q) / .2)) if t > q else None
    storm9(c, t, .34); vignette(c, .4)
STEP2 = S1('t1') + .30
def c_ladies(c, t, u, d):
    """He means Birdie. The cow thinks he means the cow."""
    k = clamp((t - STEP2) / 1.0); y0 = 700; dip = 26 * math.exp(-max(0, t - STEP2 - .85) / .5) * math.sin(max(0, t - STEP2 - .85) * 9) + 30 * ease((k - .8) / .2)
    with light_('wet9', .76), Look(c, 960, 560, eas(u, d, 1.08, 1.16), box=(0, 0, W, H)):
        farview9(c, t, 'wet9', eye=(-250, -230, 28), to=(40, 40, 22), level=21, hz=430); c.save(); c.translate(-560, 60); roof9(c, t, 'wet9', wide=700); chimney9(c, 520, RY9, 170); c.restore(); a = .1 * math.sin(t * 2)
        rocker9(c, 230, y0 + 4, 300, t, 0, mood='gasp' if k > .15 else 'happy', look=(.9, 0)) if t < STEP2 - .1 else (rocker9(c, 230, y0 + 4, 300, t, .02, empty=True), birdie9(c, 400, y0 + 6, 290, t, mood='gasp', look=(.9, 0), hands=((-.14, .14), (.20, .0)))); hero(c, 90, y0 + 6, 330, mood='shock' if k > .1 else 'calm', look=(.9, 0))
        sea9(c, t, 'wet9', 830, 7, x0=880); tx, ty = 1390, 830 + dip; cx = lerp(640, tx + 60, ease(k)); cy = lerp(y0 + 6, ty + 120, ease(k)) - 150 * math.sin(math.pi * k); st = k * 3
        def inside(c): todd9(c, -.30, .26, .62, t, hat='fire', hands=((-.18, .06), (.24, -.02 + .02 * math.sin(t * 5))), look=(-.8, 0) if k < .5 else (.6, .2), mood='happy' if k < .4 else 'gasp', talk=talk('t1', t)); (cow9(c, .10, .24, .62, t, face=-1, look=(-.5, 0)) if k >= 1 else None)
        if k < 1: tank9(c, tx, ty, 620, t, .02 * math.sin(t * 1.5) + .05 * ease((k - .7) / .3), inside, label=True); cow9(c, cx, cy, 400, t, legs=(.7 * math.sin(math.pi * k), .9 * math.sin(math.pi * k), .9 * math.sin(math.pi * k), .7 * math.sin(math.pi * k)), tilt=-.12 * math.sin(2 * math.pi * k), look=(.3, 0))
        else: tank9(c, tx, ty, 620, t, .03 * math.sin(t * 5) * math.exp(-max(0, t - STEP2 - 1) / .6), inside, label=True)
        sea9(c, t + 3, 'wet9', 990, 9); [(disc(c, tx + (R_.uniform(-330, 330)), 960 - 260 * math.sin(math.pi * clamp((t - STEP2 - .9) / .6)) * R_.random(), R_.uniform(5, 13)), fillc(c, rgb('CFE4FF'), .9)) for R_ in [random.Random(5)] for _ in range(26)] if 0 < t - STEP2 - .9 < .6 else None
        bubble9(c, 1030, 300, 560, 124, 'LADIES FIRST!', 72, k=popt(t, S0('t1'), .2, 1.8) * (1 - ease((t - STEP2 - .1) / .15)), tail=(120, 80), rot=-.02)
    storm9(c, t, .34); vignette(c, .4)
def c_jackets(c, t, u, d):
    q = A('n2d', 5) - .1; z = 1.0 if t < q else 1.18
    with light_('wet9', .76), Look(c, 960 if t < q else 1010, 560, z + .02 * u, box=(0, 0, W, H)):
        farview9(c, t, 'wet9', eye=(-160, -160, 28), to=(60, 40, 22), level=21.3, hz=430); sea9(c, t, 'wet9', 640, 7); y = 690 + 10 * math.sin(t * 1.6); tankride9(c, t, 960, y, 1120, .012 * math.sin(t * 1.2), vests=True, label=.02, cowk=dict(look=(-.2, .1), blink=bl(t)), birdk=dict(mood='happy' if False else 'calm', look=(.4, 0)), himk=dict(mood='happy', look=(-.6, 0))); sea9(c, t + 3, 'wet9', 990, 9)
        [label9(c, str(i + 1), 960 + 1120 * (.13 + .52 * vx), y - 1120 * .115, 58, popt(t, q + .35 + .16 * i, .18), INK, SUN) for i, vx in enumerate((-.44, -.12, .18, .32))]
    storm9(c, t, .34); vignette(c, .4)
def c_water(c, t, u, d):
    """What is in the water: three things that pass by."""
    q = [A('n2e', i) - .15 for i in (8, 13, len(L['n2e'].words) - 2)]; sp = 330
    with light_('wet9', .80):
        farview9(c, t, 'wet9', eye=(-120, -170, 26), to=(90, 60, 22), level=21.4, hz=360); sea9(c, t, 'wet9', 560, 8); X = lambda a, x1: x1 + 900 * (1 - out_cubic((t - a) / .8)) - 46 * max(0, t - a - .8)
        if t > q[0]: x = X(q[0], 470); [(oval(c, x + 40, 742 + 18 * i, 300 - 55 * i, 44 - 8 * i), fillc(c, ('C07AC0', 'F2D25A', '7ADCC0', 'F2A06A')[i], .34)) for i in range(4)]; c.save(); c.translate(x, 700 + 8 * math.sin(t * 2)); c.rotate(-.30); rr(c, -80, -110, 160, 180, 18); fs(c, 'D9434A', 12); rr(c, -40, -150, 80, 40, 12); fs(c, 'D9434A', 10); line(c, [(60, -110), (110, -160)], 24, inkk()); line(c, [(60, -110), (110, -160)], 11, Q('F2C14E')); text(c, 'GAS', 0, 0, 62, PAPER); c.restore()
        if t > q[1]:
            x = X(q[1], 960)
            for i, (dx, dy, r, a) in enumerate(((-130, 30, 60, .3), (-20, -20, 82, 1.1), (90, 34, 58, 2.2), (40, 80, 44, 4))): b = a + .1 * math.sin(t * 2 + i); poly(c, [(x + dx + r * math.cos(b), 710 + dy + r * math.sin(b)), (x + dx + r * .8 * math.cos(b + 1.9), 710 + dy + r * .8 * math.sin(b + 1.9)), (x + dx + r * math.cos(b + 3.6), 710 + dy + r * math.sin(b + 3.6))]); fill_stroke(c, rgb('D6F2F0'), 8, inkk()); line(c, [(x + dx - r * .2, 710 + dy - r * .2), (x + dx + r * .3, 710 + dy + r * .1)], 5, (1, 1, 1), .8)
        if t > q[2]:
            x = X(q[2], 1440); c.save(); c.translate(x, 740 + 10 * math.sin(t * 1.8)); c.rotate(.06 * math.sin(t * 1.4)); rr(c, 20, -230, 130, 170, 14); fs(c, 'FFFFFF', 12); rr(c, 8, -254, 154, 36, 12); fs(c, 'F0F4FA', 10); sv(c, 'M-130 -80 C-130 40 -60 80 10 80 C90 80 150 40 150 -60 Z'); fs(c, 'FFFFFF', 12); oval(c, 0, -80, 138, 30); fs(c, 'F0F4FA', 11); oval(c, 0, -80, 96, 17); fillc(c, '5A7A9A'); line(c, [(120, -190), (90, -186)], 14, inkk()); c.restore()
        [sea9(c, t + 2, 'wet9', 800, 9)]; y = 1010; line(c, [(-40, y), (W + 40, y)], 40, inkk()); line(c, [(-40, y), (W + 40, y)], 26, Q('DDE5EF')); c.rectangle(-40, y + 14, W + 80, 100); fl8(c, '9AA6BC')
    storm9(c, t, .30); vignette(c, .35)
def crowdline9(c, t, xs, y, s, first=0, tod='x', mood=None, up=None, vest=0, **k):
    for i, x in enumerate(xs): folk9(c, x, y + 10 * ((i * 7) % 3), s * (.94 + .04 * ((i * 5) % 3)), first + i, t, tod, mood(i) if callable(mood) else mood, hop=.02 * abs(math.sin(t * 2 + i)) if up is None else up(i), vest=(i * 3) % 7 < 3 if vest else False, flip=1 if i % 2 else -1, **k)
def c_hall(c, t, u, d):
    with light_('wet9', .68): cam = mixcam(((-150, -130, 74), (30, 0, 34), 46), ((-70, -92, 58), (30, 0, 34), 46), ease(u / d)); R = random.Random(3); P = [(2 + 42 * R.random(), -21 + 42 * R.random()) for _ in range(34)]; P = [p for p in P if not (12 < p[0] < 34 and -11 < p[1] < 11)]; ex = [(0, x, y, TOPB, lambda c, sx, sy, k, i=i: folk9(c, sx, sy, 6.2 * k, i, t, 'wet9')) for i, (x, y) in enumerate(P)]; ex.append((0, 23, 0, TOPB, lambda c, sx, sy, k: (screen(c, sx, sy, 26 * k, 'A8F0D0', .7), cam.path(c, [(14, -8, TOPB + .2), (32, -8, TOPB + .2), (32, 8, TOPB + .2), (14, 8, TOPB + .2)]) and fill_stroke(c, rgb('B8F4DA'), .7 * k, INK), [cam.ln(c, [(14 + 6 * j, -8, TOPB + .3), (14 + 6 * j, 8, TOPB + .3)], .5, INK) for j in (1, 2)]))); x = lerp(-60, -16, ease(u / 2.5)); ex.append((None, x, -14, 22, lambda c, sx, sy, k: tankride9(c, t, sx, sy - 2 * k, 17 * k, .02, vests=True))); town9(c, cam, 22, 'wet9', t, extras=ex)
    storm9(c, t, .32); vignette(c, .4)
def c_window(c, t, u, d):
    """The window, and everybody round it."""
    with light_('wet9', .70), Look(c, 960, 620, eas(u, d, 1.12, 1.5), box=(0, 0, W, H)):
        hallroof9(c, t, 'wet9', far=lambda c: farview9(c, t, 'wet9', eye=(20, -24, 42), to=(-200, 260, 26), level=22, hz=470)); crowdline9(c, t, (420, 560, 1330, 1480, 1620), 796, 330, 3, 'wet9'); skylight9(c, 960, 880, 640, 96, t, .9 + .1 * math.sin(t * 2))
        hero(c, 610, 850, 330, lean=.5, crouch=.3, look=(.6, .9), mood='shock', hands=((.10, .20), (.24, .16))); birdie9(c, 1330, 850, 280, t, lean=.45, facing=-1, look=(-.6, .9), mood='gasp'); mabel9(c, 1200, 960, 230, t, facing=-1, lean=-.3, look=(-.6, .8), mood='wide'); cow9(c, 330, 940, 330, t, look=(.7, .6)); screen(c, 960, 760, 620, 'A8F0D0', .30)
    storm9(c, t, .30); vignette(c, .45)
TROUTIN = A('n2h', 9) - .1
def c_ball(c, t, u, d):
    x = lambda q: 2100 - 330 * q; v = t - TROUTIN
    ballroom9(c, t, (lambda c: trout9(c, x(v), 470 + 30 * math.sin(t * 1.3), 330, t, face=-1, look=-1)) if v > 0 else None, camx=eas(u, d, -40, 60)); vignette(c, .4)
def c_dance(c, t, u, d):
    """Closer: the piano up there, the chairs, and somebody on his way."""
    v = t - TROUTIN; q = A('n2h', 9) - .3; k = ease((t - q) / .9)
    with Look(c, lerp(1230, 960, k), lerp(330, 520, k), lerp(1.62, 1.06, k), box=(0, 0, W, H)): ballroom9(c, t, (lambda c: trout9(c, 2100 - 330 * v, 470 + 30 * math.sin(t * 1.3), 330, t, face=-1, look=-1)) if v > 0 else None, camx=60)
    vignette(c, .4)
def c_trout(c, t, u, d):
    v = t - TROUTIN
    with Look(c, eas(u, d, 1010, 880), 480, eas(u, d, 1.25, 1.42), box=(0, 0, W, H)): ballroom9(c, t, lambda c: trout9(c, 2100 - 330 * (v if v < 2.6 else 2.6 + (v - 2.6) * .42), 470 + 30 * math.sin(t * 1.3), 380, t, face=-1, look=-1), camx=60)
    vignette(c, .45)
def c_faces(c, t, u, d):
    """What the trout sees: a ring of faces."""
    grad(c, 0, 0, 0, H, [(0, '0E1636'), (1, '1A2450')]); c.paint(); storm = 0
    with light_('wet9', .80):
        for i, (x, y, r, w) in enumerate(((330, 250, 118, 9), (640, 170, 116, 14), (1290, 160, 118, 20), (1610, 260, 120, 25), (300, 760, 122, 31), (1640, 770, 122, 37))): head4(c, x, y, r, PEOPLE9[w], 0.0, look=((960 - x) / 900, (540 - y) / 600), mood='shock', t=t, seed=i)
        cowhead9(c, 960, 930, 150, t, look=(0, -.8), blink=bl(t)); head(c, 700, 640, 128, mood='shock', look=(.5, -.2)); bhead9(c, 1240, 640, 128, 'gasp', (-.5, -.2), t=t); mhead9(c, 960, 500, 150, 'wide' if not talk('m2', t) else 'calm', (0, 0), talk('m2', t), t=t)
    c.set_source_rgba(*rgb('8FF0C8'), .16); c.paint(); [line(c, [(x, -20), (x, H + 20)], 34, rgb('0A3844')) for x in (480, 1440)]; line(c, [(-20, 40), (W + 20, 40)], 60, rgb('0A3844')); line(c, [(-20, H - 30), (W + 20, H - 30)], 60, rgb('0A3844')); [line(c, [(200 + 480 * i, 90), (60 + 480 * i, 420)], 16, (1, 1, 1), .16) for i in range(4)]
    for i in range(18): R = random.Random(i); v = (t * R.uniform(.1, .2) + R.random()) % 1; disc(c, R.uniform(80, W - 80), H - v * H, R.uniform(4, 12)); c.set_source_rgba(.85, 1, .95, .6); c.set_line_width(3); c.stroke()
    raindots9(c, t, 60, a=.4); vignette(c, .5)
def c_quiet(c, t, u, d):
    q = A('n2j', 14) - .1; m = clamp((t - q - .3) / .3)
    with light_('wet9', .70), Look(c, eas(u, d, 900, 1000), 600, eas(u, d, 1.06, 1.24), box=(0, 0, W, H)):
        hallroof9(c, t, 'wet9', far=lambda c: farview9(c, t, 'wet9', eye=(20, -24, 42), to=(-200, 260, 26), level=22.4, hz=470)); crowdline9(c, t, [250 + 125 * i for i in range(13)], 790, 300, 6, 'wet9', mood=lambda i: ('shock', None, 'sorry')[i % 3], up=lambda i: 0); skylight9(c, 560, 880, 420, 70, t, .8); screen(c, 560, 760, 460, 'A8F0D0', .22)
        hero(c, 820, 900, 360, mood='scared', look=(.4, -.1)); todd9(c, 1330, 900, 440, t, hat=None, hands=((-.10, .10), (.10, .10)), mood='worry', look=(-.4, .1)); mabel9(c, 1060, 920, 270, t, mood='calm' if m < .1 else 'gasp', look=(0, 0), hands=((-.17, .17), (.17, .17)) if m < .3 else ((-.10, -.02), (.17, .17))); birdie9(c, 620, 910, 290, t, mood='worry'); cow9(c, 1620, 940, 350, t, face=-1, look=(-.4, .1), chew=0)
    storm9(c, t, .36); vignette(c, .5); fade_out(c, u, d, .35)
NOHUD |= {'card1', 'card2', 'b_tub'}
FACTS = [(A('n1c', 3), A('n1c', 8) + .3, 'National Weather Service'), (A('n1c', len(L['n1c'].words) - 4), S1('n1c') + .3, 'Ready.gov'), (A('n1e', 12), A('n1e', 23), 'Ready.gov'), (A('n1i', 14), S1('n1i') + .3, 'Ready.gov'), (A('n2e', 1), A('n2e', 9), 'CDC'), (A('n1a', 11), S1('n1a') + .2, 'U.S. Geological Survey')]
SHOTS_B = [(CS[1], card1), (A('n1a', 7) - .10, b_slide), (S0('n1b') - .10, b_tub), (S0('n1c') - .10, b_phone), (A('n1c', 9) - .10, b_road), (S0('n1d') - .10, b_door), (S0('n1e') - .10, b_up), (A('n1e', len(L['n1e'].words) - 7) - .08, b_climb), (S0('n1f') - .10, b_somebody), (S0('n1g') - .10, b_questions), (S0('b2') + .10, b_one), (S0('n1h') - .10, b_laugh), (S0('n1i') - .10, b_call), (S0('n1j') - .10, b_toad),
           (CS[2], card2), (S0('n2b') - .10, c_todd), (S0('n2c') - .10, c_tank), (S0('t1') - .12, c_ladies), (S0('n2d') - .10, c_jackets), (S0('n2e') - .10, c_water), (S0('n2f') - .10, c_hall), (A('n2f', 12) - .10, c_window), (S0('n2g') - .10, c_ball), (A('n2h', 4) - .15, c_dance), (S0('n2i') - .12, c_trout), (S0('m2') - .22, c_faces), (S0('n2j') - .10, c_quiet)]
