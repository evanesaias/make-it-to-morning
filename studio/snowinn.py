"""Downhill From Here, the ski hotel of Long 13, from outside: `front13` with snow at any height (in feet, up to the roof), its sign on the roof with every bulb, a chairlift, the front door; `cut13`: the same house cut open, with a temperature in every room, a boiler room in the corner of the basement, and noises that come out of the rooms;
`slope13`: the mountain behind it with a slab that breaks, a cloud of snow that comes down, the hotel and the road at its foot. Light: S13, outside and inside. Use after `import widescreen`."""
from flapboard import *
from leapfolk import *
FT = 15.0                                    # pixels per foot of the hotel at zoom 1
S13 = {
 'dusk13':  dict(sky=('2B2A6E', '6D4AA0', 'D9739A', 'FFC08A'), snow=('FFDCC2', 'DDAAC4', '9080C0', '5B5AA0'), k=.93, tint='3A2A66', st=.12),
 'storm13': dict(sky=('0A0F2E', '172152', '2C3C78', '4C6098'), snow=('94A8DC', '6276B8', '374884', '1D2856'), k=.60, tint='0E1438', st=0),
 'deep13':  dict(sky=('050820', '0D153E', '1C2A5C', '35487E'), snow=('7C92CE', '4C61A6', '283872', '131C48'), k=.52, tint='0A1030', st=0),
 'grey13':  dict(sky=('6D7FA8', '8C9CC0', 'AEBBD6', 'CBD4E6'), snow=('F4F7FD', 'D6DFF0', 'AEBCDB', '8393BE'), k=.88, tint='4A5A88', st=0),
 'av13':    dict(sky=('050A26', '0E1F56', '2A5098', '6C93D2'), snow=('B9D0F6', '7E9CDA', '4460A8', '22346C'), k=.64, tint='0C1840', st=.9),
 'last13':  dict(sky=('0A1238', '20306E', '4A5AA4', 'A48ABC'), snow=('CBD1F0', '929ED4', '5864A6', '2C376E'), k=.70, tint='161E50', st=.45),
 'sun13':   dict(sky=('4A78CC', '9E9AD0', 'FFB28A', 'FFE3A0'), snow=('FFF6DE', 'FFD4B4', 'CCA0C8', '7F86C8'), k=1.0, tint='4A3A78', st=0),
 'blue13':  dict(sky=('2E86E0', '6CB6F2', 'B4DCFA', 'E6F4FE'), snow=('FFFFFF', 'E8F2FD', 'C0DAF4', '8DB6E6'), k=1.0, tint='2A5CA0', st=0),
 'april13': dict(sky=('4AA8EC', '86CBF6', 'C4E8FA', 'F6FAEC'), snow=('A8DC78', '7CC463', '56A65A', '3A8450'), k=1.0, tint='2A6A5A', st=0),
 'warm13':  dict(sky=('2B2A6E',) * 4, snow=('FFFFFF',) * 4, k=.96, tint='3A2340', st=0),
 'dim13':   dict(sky=('10163E',) * 4, snow=('FFFFFF',) * 4, k=.66, tint='161A40', st=0),
 'dark13':  dict(sky=('0A0F2E',) * 4, snow=('FFFFFF',) * 4, k=.44, tint='0B1032', st=0),
 'pale13':  dict(sky=('9DB2D8',) * 4, snow=('FFFFFF',) * 4, k=.86, tint='4A5E92', st=0),
 'cell13':  dict(sky=('0A0F2E',) * 4, snow=('FFFFFF',) * 4, k=.46, tint='0E1028', st=0),
 'den13':   dict(sky=('2A1220',) * 4, snow=('FFFFFF',) * 4, k=.78, tint='2C1424', st=0),
 'hush13':  dict(sky=('182456',) * 4, snow=('FFFFFF',) * 4, k=.64, tint='1A2860', st=0),
 'gold13':  dict(sky=('FFC88A',) * 4, snow=('FFFFFF',) * 4, k=1.0, tint='7A4668', st=0),
 'spring13': dict(sky=('86CBF6',) * 4, snow=('FFFFFF',) * 4, k=1.0, tint='3A6A5A', st=0),
}
for q in S13.values(): q.update(sea=q['snow'], crest='FFFFFF')
OC.update(S13)
class light13(light_): pass
def sn(tod, i): return rgb(OC[tod]['snow'][i])
def skyc(tod, i): return rgb(OC[tod]['sky'][i])
# ---------------- sky, weather ----------------
def sky13(c, tod, hz=700, t=0.0, clouds=5, seed=3):
    P = OC[tod]
    def draw(c):
        vgrad(c, [(i / 3, q) for i, q in enumerate(P['sky'])], 0, hz, 2600, 1300)
        if P['st'] > .05: R = random.Random(seed); [(disc(c, R.uniform(0, 2600), hz * R.random() ** .9 + 14, R.choice((1.2, 1.5, 2.0, 2.8))), fillc(c, (1, 1, .95), R.uniform(.25, .95) * P['st'])) for _ in range(int(340 * P['st']))]
    s = once(('sky13', tod, hz), 2600, 1300, draw, False); c.set_source_surface(s, -340, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); R = random.Random(seed)
    for i in range(clouds): w = R.uniform(260, 520); x = (R.uniform(0, 2500) + t * R.uniform(5, 12)) % 2700 - 400; cloudbank(c, x, hz * R.uniform(.14, .62), w, w * .26, mix(skyc(tod, 2), (1, 1, 1), .30), .55, i + seed)
def fall13(c, t, a=1.0, wind=1.0, fall=1.0, layers=(0, 1, 2), scale=1.0):
    if a > .02: snow(c, t, wind, fall, a, layers, scale)
def pine13(c, x, y, h, tod, seed=1, load=1.0, sway=0.0):
    """A fir with snow on it. (x, y): its foot."""
    R = random.Random(seed); g = mix(rgb('2C6A5C'), skyc(tod, 1), .25); s_ = sn(tod, 0)
    with At(c, x, y, h, sway):
        rr(c, -.035, -.14, .07, .15, .01); fs(c, '6A4636', .014)
        for i in range(4):
            yb = -.08 - .205 * i; w = .31 - .062 * i; yt = yb - .36; sv(c, f'M0 {yt} C{w * .30} {yt + .16} {w * .8} {yb - .06} {w} {yb} C{w * .6} {yb + .035} {w * .3} {yb - .01} 0 {yb + .02} C{-w * .3} {yb - .01} {-w * .6} {yb + .035} {-w} {yb} C{-w * .8} {yb - .06} {-w * .30} {yt + .16} 0 {yt} Z'); fs(c, g, .016)
            if load > .05: sv(c, f'M0 {yt} C{w * .26} {yt + .13} {w * .66} {yb - .08} {w * .90} {yb - .02} C{w * .60} {yb - .07} {w * .50} {yb - .02} {w * .30} {yb - .09} C{w * .10} {yb - .03} {-w * .16} {yb - .11} {-w * .36} {yb - .05} C{-w * .56} {yb - .09} {-w * .74} {yb - .02} {-w * .90} {yb - .02} C{-w * .66} {yb - .08} {-w * .26} {yt + .13} 0 {yt} Z'); fl8(c, mix(s_, sn(tod, 1), .12 * R.random()), load, 1.0)
def drift13(c, y, tod, amp=26, x0=-200, x1=2120, seed=1, i=0, ink=0.0, step=40, depth=900, f=1.0):
    """A soft ridge of snow at height y, down to the bottom of the picture."""
    R = random.Random(seed); ph = [R.uniform(0, 6.3) for _ in range(3)]; Y = lambda x: y - amp * (.55 * math.sin(x / 260 * f + ph[0]) + .3 * math.sin(x / 113 * f + ph[1]) + .15 * math.sin(x / 61 * f + ph[2])); P = [(x, Y(x)) for x in range(int(x0), int(x1) + step, step)]
    c.new_path(); c.move_to(x0, y + depth); [c.line_to(*p) for p in P]; c.line_to(x1 + step, y + depth); c.close_path(); g = cairo.LinearGradient(0, y - amp, 0, y + min(depth, 420)); g.add_color_stop_rgb(0, *sn(tod, i)); g.add_color_stop_rgb(1, *sn(tod, min(3, i + 1))); c.set_source(g); c.fill()
    if ink > 0: line(c, P, 9, inkk(), ink)
    return Y
# ---------------- the hotel ----------------
WOOD, WOODL, WOODDK, ROOF, SHUT, STONE = 'B5713F', 'D08E54', '7C4A2C', '8E3B3A', '2E8C7E', 'A9A2AE'
HX, HW, GY = 960, 1000, 960                  # middle, width, the ground
def fly(f): return GY - 150 * f              # the floor of storey f
def sign13(c, x, y, w, t=0.0, on=1.0, words='DOWNHILL FROM HERE', rot=0.0, posts=True, snowy=1.0, broken=0.0, up=None, tod='storm13'):
    """The big letters on the roof, with bulbs. up: how many letters are lit already (None: all of them)."""
    n = len(words); size = w / tw(words, 100) * 100 * .93; h = size * .80
    with At(c, x, y, 1, rot):
        if posts: [line(c, [(w * k, 0), (w * k, 74)], 15, inkk()) or line(c, [(w * k, 0), (w * k, 74)], 7, Q('8A92B0')) for k in (-.46, -.28, -.09, .09, .28, .46)]; [line(c, [(w * a, 70), (w * b, 4)], 8, inkk()) for a, b in ((-.46, -.28), (-.09, .09), (.28, .46))]
        rr(c, -w * .52, -h * 1.32, w * 1.04, h * 1.62, 16); fs(c, '35406E', 10); rr(c, -w * .508, -h * 1.24, w * 1.016, h * 1.46, 12); c.set_source_rgba(*Q('5A6AA6'), .55); c.set_line_width(4); c.stroke()
        c.select_font_face('Lilita One'); c.set_font_size(size); xx = -tw(words, size) / 2; k_ = 0
        for i, ch in enumerate(words):
            a = tw(ch, size)
            if ch != ' ':
                f = on * (1.0 if up is None else clamp((up - k_) * 3)); f *= (1 if math.sin(t * 23 + i * 7) > -.2 else .15) if broken > random.Random(i).random() else 1.0; k_ += 1
                if f > .05: glow(c, xx + a / 2, -size * .33, size * .95, rgb('FFC860'), .50 * f)
                text(c, ch, xx, 0, size, mix(Q('B9A48C'), rgb('FFE9A8'), f), stroke=size * .045, align='l', stroke_col=inkk())
            xx += a
        nb = 34
        for i in range(nb):      # the row of bulbs that runs round
            for yy in (-h * 1.24, h * .22): f = on * (.45 + .55 * ((i + int(t * 5)) % 3 == 0)); disc(c, -w * .49 + w * .98 * i / (nb - 1), yy, 5.5); fillc(c, mix(Q('8A7A6A'), rgb('FFF0B8'), f))
        if snowy > .05: sv(c, f'M{-w * .525} {-h * 1.30} C{-w * .5} {-h * 1.56} {-w * .3} {-h * 1.50} {-w * .2} {-h * 1.54} C{0} {-h * 1.62} {w * .1} {-h * 1.46} {w * .3} {-h * 1.55} C{w * .42} {-h * 1.60} {w * .52} {-h * 1.52} {w * .525} {-h * 1.30} C{w * .3} {-h * 1.22} {-w * .3} {-h * 1.24} {-w * .525} {-h * 1.30} Z'); fs(c, sn(tod, 0), 8, 1.0)
def window13(c, x, y, w, h, lit=0.0, shutters=True, tod='storm13', box=True):
    if shutters: [(rr(c, x + k * w * .78 - w * .22, y, w * .44, h, 5), fs(c, SHUT, 7), [line(c, [(x + k * w * .78 - w * .13, y + h * q), (x + k * w * .78 + w * .13, y + h * q)], 3, inkk(), .35) for q in (.2, .4, .6, .8)]) for k in (-1, 1)]
    if lit > .05: glow(c, x, y + h / 2, w * 2.0, rgb('FFC25A'), .42 * lit)
    rr(c, x - w / 2, y, w, h, 6); fill_stroke(c, mix(mix(Q('26315E'), skyc(tod, 2), .25), rgb('FFD98A'), lit), 9, inkk()); line(c, [(x, y + 4), (x, y + h - 4)], 6, inkk()); line(c, [(x - w / 2 + 4, y + h * .42), (x + w / 2 - 4, y + h * .42)], 6, inkk())
    if box: rr(c, x - w * .60, y + h, w * 1.2, 13, 4); fs(c, WOODDK, 6)
def frontdoor13(c, x, y, w, h, op=0.0, lit=1.0, word=True, inside=None):
    """The automatic door from outside: two panes of glass. op: 0..1 open."""
    rr(c, x - w / 2 - 16, y - h - 16, w + 32, h + 18, 8); fs(c, WOODDK, 9); rr(c, x - w / 2, y - h, w, h, 3); fillc(c, mix(Q('1B2248'), rgb('FFCF86'), .85 * lit))
    if inside: c.save(); c.rectangle(x - w / 2, y - h, w, h); c.clip(); inside(c); c.restore()
    for k in (-1, 1):
        xx = x + (k - 1) * w / 4 + k * w * .5 * op * .92; c.save(); c.rectangle(x - w / 2 - 14, y - h, w + 28, h); c.clip(); rr(c, xx, y - h, w / 2, h, 4); c.set_source_rgba(.80, .92, 1, .16); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke(); rr(c, xx + 5, y - h + 5, w / 2 - 10, h - 10, 3); c.set_source_rgb(*Q('C9D2E4')); c.set_line_width(4); c.stroke(); poly(c, [(xx + w * .08, y - h * .95), (xx + w * .20, y - h * .95), (xx + w * .10, y - h * .55), (xx + w * .04, y - h * .55)]); fillc(c, (1, 1, 1), .22); c.restore()
def front13(c, t, tod='storm13', cam=(960, 540, 1.0), ft=13.0, sign=1.0, lit=None, front=None, behind=None, chimney=True, flag=True, dooropen=0.0, snowfall=1.0, wind=1.0, lift=True, up=None, words='DOWNHILL FROM HERE', signrot=0.0, signoff=(0, 0), hole=0.0, trees=True, roofsnow=1.0, over=None, inside=None, broken=0.0, porch=True, mount=True):
    """The hotel from the front. ft: how high the snow stands. lit: function (storey, column) -> 0..1. hole: 0..1 the tunnel through the snow in front of the door."""
    lit = lit or (lambda f, q: 1.0 if (f, q) in ((2, 1), (3, 4)) else 0.0); base = GY - ft * FT
    with light13(tod):
        with Look(c, *cam, box=(-300, -60, 2220, 1180)):
            c.save(); c.translate(0, 0); sky13(c, tod, 760, t, 4 if OC[tod]['k'] > .8 else 3); c.restore()
            if mount:      # the mountain behind
                for P_, i, k in (([(-300, 640), (60, 330), (300, 420), (640, 90), (980, 60), (1330, 240), (1640, 170), (1990, 420), (2260, 520)], 2, .42), ([(-300, 760), (180, 610), (520, 690), (900, 560), (1400, 650), (1800, 560), (2260, 700)], 1, .30)): c.new_path(); c.move_to(-320, 1200); [c.line_to(*p) for p in P_]; c.line_to(2300, 1200); c.close_path(); fillc(c, mix(sn(tod, i), skyc(tod, 2), k))
                poly(c, [(640, 90), (980, 60), (1130, 134), (1010, 190), (930, 150), (850, 230), (760, 170), (690, 240), (560, 170)]); fillc(c, sn(tod, 0), .55)
            if lift:      # the chairlift
                line(c, [(1500, 520), (2260, 210)], 7, inkk()); line(c, [(1500, 548), (2260, 238)], 5, inkk(), .8)
                for px, ph in ((1620, 940), (2010, 940)): yy = 520 - (px - 1500) * .408; line(c, [(px, yy - 10), (px, ph)], 26, inkk()); line(c, [(px, yy - 10), (px, ph)], 13, Q('6E7AA0')); line(c, [(px - 44, yy + 12), (px + 44, yy - 26)], 20, inkk()); line(c, [(px - 44, yy + 12), (px + 44, yy - 26)], 9, Q('8E9AC0'))
                for i, px in enumerate((1560, 1790, 1950, 2140)): yy = 520 - (px - 1500) * .408 + 22; sw = .10 * math.sin(t * 1.4 + i) * wind; c.save(); c.translate(px, yy); c.rotate(sw); line(c, [(0, 0), (6, 66)], 7, inkk()); rr(c, -40, 96, 88, 20, 8); fs(c, 'E8503E', 6); rr(c, -44, 58, 92, 34, 8); fs(c, 'E8503E', 6); (rr(c, -46, 84 - 10, 96, 16, 8), fl8(c, sn(tod, 0), 1, 1)) if roofsnow > .3 else None; c.restore()
            if trees: [pine13(c, x, y, h, tod, s, roofsnow, .008 * math.sin(t * 1.3 + s) * wind) for x, y, h, s in ((40, 900, 330, 1), (250, 930, 430, 2), (1690, 930, 400, 3), (1870, 905, 300, 4), (2120, 930, 420, 5), (-170, 930, 400, 6))]
            if behind: behind(c)
            x0, x1 = HX - HW / 2, HX + HW / 2
            if chimney: rr(c, x1 - 250, 190, 78, 190, 5); fs(c, STONE, 9); rr(c, x1 - 262, 176, 102, 26, 6); fs(c, '8E8794', 8); [line(c, [(x1 - 246, y), (x1 - 176, y)], 3, inkk(), .3) for y in (232, 262, 292)]; (sv(c, f'M{x1 - 266} 180 C{x1 - 256} 146 {x1 - 166} 142 {x1 - 156} 180 Z'), fs(c, sn(tod, 0), 7, 1)) if roofsnow > .2 else None
            if flag: line(c, [(x0 + 60, 372), (x0 + 60, 96)], 13, inkk()); line(c, [(x0 + 60, 372), (x0 + 60, 96)], 5, Q('E3E8F5')); w_ = [math.sin(t * 7 * wind + q * 1.1) * 7 * q / 4 for q in range(5)]; poly(c, [(x0 + 62 + 24 * q, 100 + w_[q]) for q in range(5)] + [(x0 + 62 + 24 * q, 152 + w_[q]) for q in range(4, -1, -1)]); fs(c, 'FFC23D', 7)
            # the walls
            rr(c, x0, fly(4) + 0, HW, 600, 6); fs(c, WOOD, 12); [line(c, [(x0 + 8, y), (x1 - 8, y)], 3, inkk(), .20) for y in range(int(fly(4)) + 24, GY, 24)]
            rr(c, x0, fly(1), HW, 150, 4); fs(c, STONE, 10); R = random.Random(4); [(rr(c, R.uniform(x0 + 8, x1 - 80), R.uniform(fly(1) + 8, GY - 36), R.uniform(44, 84), R.uniform(22, 34), 9), c.set_source_rgba(*inkk(), .16), c.set_line_width(4), c.stroke()) for _ in range(34)]
            for f in range(4):
                for q in range(7):
                    if f == 0 and q in (3,): continue
                    window13(c, x0 + 86 + 138 * q, fly(f + 1) + 34, 54, 78, lit(f, q), True, tod)
            for f in (2, 3):      # balconies
                y = fly(f); rr(c, x0 - 26, y - 10, HW + 52, 20, 5); fs(c, WOODDK, 8); [line(c, [(x, y - 52), (x, y - 8)], 8, inkk()) or line(c, [(x, y - 52), (x, y - 8)], 3.5, Q(WOODL)) for x in range(int(x0) - 16, int(x1) + 26, 22)]; rr(c, x0 - 28, y - 60, HW + 56, 14, 6); fs(c, WOODDK, 7)
                if roofsnow > .15: sv(c, f'M{x0 - 32} {y - 58} C{x0 + 100} {y - 84} {x0 + 260} {y - 70} {HX} {y - 82} C{x1 - 260} {y - 70} {x1 - 90} {y - 86} {x1 + 32} {y - 58} Z'); fs(c, sn(tod, 0), 6, 1)
            # the roof, wide and flat, with the sign on it
            sv(c, f'M{x0 - 110} {fly(4) + 26} L{HX - 330} 236 L{HX + 330} 236 L{x1 + 110} {fly(4) + 26} L{x1 + 90} {fly(4) + 52} L{x0 - 90} {fly(4) + 52} Z'); fs(c, ROOF, 12); [line(c, [(lerp(HX - 330, x0 - 110, q), lerp(236, fly(4) + 26, q)), (lerp(HX + 330, x1 + 110, q), lerp(236, fly(4) + 26, q))], 4, inkk(), .25) for q in (.3, .6)]
            if roofsnow > .05: d = 30 * roofsnow; sv(c, f'M{x0 - 122} {fly(4) + 34} C{x0 - 60} {fly(4) - 40 - d} {HX - 420} {250 - d} {HX - 334} {226 - d} C{HX - 200} {208 - d} {HX + 200} {212 - d} {HX + 334} {226 - d} C{HX + 420} {250 - d} {x1 + 60} {fly(4) - 40 - d} {x1 + 122} {fly(4) + 34} C{x1 + 40} {fly(4) + 58} {x1 - 60} {fly(4) + 16} {x1 - 190} {fly(4) + 38} C{HX + 200} {fly(4) + 14} {HX + 60} {fly(4) + 44} {HX - 120} {fly(4) + 20} C{x0 + 200} {fly(4) + 48} {x0 + 60} {fly(4) + 14} {x0 - 122} {fly(4) + 34} Z'); fs(c, sn(tod, 0), 9, 1); R = random.Random(9); [(poly(c, [(x, fly(4) + 26), (x + 15, fly(4) + 26), (x + 7, fly(4) + 26 + R.uniform(26, 62))]), fillc(c, mix((.85, .93, 1), sn(tod, 0), .4)), poly(c, [(x, fly(4) + 26), (x + 15, fly(4) + 26), (x + 7, fly(4) + 60)], False), c.new_path()) for x in range(int(x0) - 60, int(x1) + 60, 64)]
            if sign > .01: sign13(c, HX + signoff[0], 150 + signoff[1], 900, t, sign if sign <= 1 else 1, words, signrot, True, roofsnow, broken, up, tod)
            # the front door
            if porch: rr(c, HX - 150, fly(1) - 8, 300, 26, 6); fs(c, ROOF, 9); (sv(c, f'M{HX - 160} {fly(1) - 6} C{HX - 90} {fly(1) - 46} {HX + 90} {fly(1) - 46} {HX + 160} {fly(1) - 6} Z'), fs(c, sn(tod, 0), 7, 1)) if roofsnow > .15 else None
            frontdoor13(c, HX, GY, 150, 122, dooropen, lit(0, 3), inside=inside)
            if over: over(c)
            # the snow, up to `ft`
            if ft > .1:
                Y = drift13(c, base - 6, tod, 14 + min(30, ft * 1.6), -320, 2260, 5, 0, .0, 30); 
                for k in range(3): drift13(c, base + 70 + 86 * k, tod, 20, -320, 2260, 8 + k, 0 if k == 0 else 1, 0, 40) if base + 70 + 86 * k < 1200 else None
                if hole > .02: oval(c, HX, base + 8, 118 * hole, 30 * hole); fill_stroke(c, mix(sn(tod, 2), INK, .25), 8, inkk()); oval(c, HX, base + 14, 96 * hole, 20 * hole); fillc(c, mix(sn(tod, 3), INK, .4))
            if front: front(c, base)
        fall13(c, t, snowfall, 1.0 * wind, 1.0)

# ---------------- the same house, cut open ----------------
COLS = 7
def room_xy(f, q): return HX - HW / 2 + 10 + 140 * q, fly(f + 1) + 8      # upper left corner of room q on storey f; storey -1 is the basement
def tempc(v): return mix(rgb('2C4A9C'), rgb('FF8A3C'), clamp(v)) if v > .02 else rgb('26407F')
def cut13(c, t, tod='storm13', cam=(960, 560, 1.0), ft=13.0, temp=None, him=None, words=None, sign=True, front=None, dark=0.0, guests=0, doorline=0.0, marks=None, snowfall=.8, chimney=True, inside=None, lobby=True):
    """temp(storey, room) -> 0..1: blue is cold. The boiler room is (-1, 0). him: (storey, room as a number with a fraction). guests: how many small lights are in the boiler room."""
    temp = temp or (lambda f, q: 1.0 if (f, q) == (-1, 0) else 0.0); x0, x1 = HX - HW / 2, HX + HW / 2
    with light13(tod):
        with Look(c, *cam, box=(-300, -60, 2220, 1300)):
            sky13(c, tod, 760, t, 3); drift13(c, GY - ft * FT, tod, 34, -320, 2260, 5, 0, 0, 30); drift13(c, GY - ft * FT + 120, tod, 22, -320, 2260, 9, 1, 0, 40); c.rectangle(-320, GY + 4, 2600, 400); fillc(c, mix(Q('6A4A42'), INK, .15)); R = random.Random(2); [(oval(c, R.uniform(-300, 2200), R.uniform(GY + 40, 1290), R.uniform(14, 44), R.uniform(9, 22)), fillc(c, mix(Q('8A6658'), INK, .1))) for _ in range(60)]
            sv(c, f'M{x0 - 100} {fly(4) + 14} L{HX - 330} 236 L{HX + 330} 236 L{x1 + 100} {fly(4) + 14} Z'); fs(c, ROOF, 12); sv(c, f'M{x0 - 112} {fly(4) + 14} C{x0 - 60} {fly(4) - 60} {HX - 420} 220 {HX - 334} 196 C{HX - 200} 178 {HX + 200} 182 {HX + 334} 196 C{HX + 420} 220 {x1 + 60} {fly(4) - 60} {x1 + 112} {fly(4) + 14} Z'); fs(c, sn(tod, 0), 9, 1)
            if chimney: rr(c, x1 - 250, 150, 78, 90, 5); fs(c, STONE, 9)
            if sign: sign13(c, HX, 128, 900, t, 1.0, tod=tod)
            rr(c, x0 - 10, fly(4), HW + 20, 600 + 178, 6); fs(c, WOODDK, 12)
            for f in range(-1, 4):
                for q in range(COLS):
                    x, y = room_xy(f, q); v = temp(f, q); col = tempc(v)
                    if lobby and f == 0 and q in (2, 3, 4, 5):
                        if q > 2: continue
                        w_ = 140 * 4 - 12
                    else: w_ = 128
                    c.rectangle(x, y, w_, 134); fillc(c, mix(col, INK, .10 * (f == -1))); (glow(c, x + 64, y + 74, 120, rgb('FFB060'), .55 * v) if v > .1 else None)
                    c.rectangle(x, y + 112, w_, 22); fillc(c, mix(col, INK, .30)); ic = mix(col, (1, 1, 1), .30 + .25 * v)
                    if f > 0 or (f == 0 and q in (0, 1, 6)): rr(c, x + 14, y + 84, 70, 30, 6); fillc(c, ic); rr(c, x + 12, y + 62, 14, 52, 5); fillc(c, ic); rr(c, x + 28, y + 74, 24, 14, 6); fillc(c, mix(ic, (1, 1, 1), .4)); rr(c, x + 92, y + 24, 26, 32, 4); fillc(c, mix(col, INK, .35))
                    if f == -1 and q > 0: [(rr(c, x + 14 + 36 * i, y + 78 - 8 * (i % 2), 28, 36 + 8 * (i % 2), 4), fillc(c, mix(ic, INK, .1))) for i in range(3)]; line(c, [(x, y + 16), (x + 128, y + 16)], 8, mix(ic, INK, .2))
            # lobby: stairs, desk, door
            x, y = room_xy(0, 2); ic = mix(tempc(temp(0, 2)), (1, 1, 1), .34); [line(c, [(x + 10 + 15 * i, y + 112 - 12 * i), (x + 25 + 15 * i, y + 112 - 12 * i), (x + 25 + 15 * i, y + 100 - 12 * i)], 6, ic) for i in range(8)]; rr(c, x + 210, y + 70, 130, 44, 5); fillc(c, ic); rr(c, x + 222, y + 18, 90, 36, 4); fillc(c, INK); [(c.rectangle(x + 228 + 13 * i, y + 24 + 9 * r, 10, 6), fillc(c, 'FFD35A' if r else FACE)) for r in range(3) for i in range(6)]
            c.rectangle(x + 440, y + 10, 84, 104); fillc(c, mix(sn(tod, 0), tempc(0), .3 if ft > 6 else .8)); c.set_source_rgb(*inkk()); c.set_line_width(7); c.rectangle(x + 440, y + 10, 84, 104); c.stroke(); line(c, [(x + 482, y + 10), (x + 482, y + 114)], 6, inkk())
            for f in range(-1, 4): line(c, [(x0, fly(f + 1) + 1), (x1, fly(f + 1) + 1)], 12, inkk())
            for q in range(1, COLS): [line(c, [(x0 + 4 + 140 * q, fly(f + 1)), (x0 + 4 + 140 * q, fly(f))], 10, inkk()) for f in range(-1, 4) if not (lobby and f == 0 and q in (3, 4, 5))]
            line(c, [(x0, fly(0)), (x0, fly(-1)), (x1, fly(-1)), (x1, fly(0))], 14, inkk())
            bx, by = room_xy(-1, 0)
            if guests:
                for i in range(guests): px, py = bx + (40, 78, 94, 108)[i], by + (84, 98, 92, 100)[i]; r = 17 if i == 0 else 6; glow(c, px, py, r * 3, rgb('FFE08A'), .8); disc(c, px, py, r); fillc(c, 'FFF0B0')
            if doorline > .02: line(c, [(bx + 132, by + 40), (bx + 132, by + 126)], 9, rgb('FF9A3C'), doorline); glow(c, bx + 132, by + 86, 90, rgb('FF9A3C'), .6 * doorline)
            if him: f, q = him[:2]; hx, hy = room_xy(f, 0); hero(c, hx + 140 * q, hy + 114, 74, halo=False, pack=False, **(him[2] if len(him) > 2 else {}))
            if inside: inside(c)
            if front: front(c)
        fall13(c, t, snowfall, .7, 1.0, (0, 1))
        if dark > .02: night(c, dark, ())
if __name__ == '__main__':
    def draw(c, t):
        i = int(t); u = 1.3
        if i == 0: front13(c, u, 'storm13', ft=13)
        elif i == 1: front13(c, u, 'dusk13', ft=1, lit=lambda f, q: 1.0 if (f * 3 + q) % 3 else 0, snowfall=.4)
        elif i == 2: front13(c, u, 'av13', ft=19, sign=0, chimney=False, flag=False, snowfall=0)
        elif i == 3: front13(c, u, 'blue13', ft=20, words='DO NOT DISTURB', snowfall=0)
        elif i == 4: cut13(c, u, him=(1, 3.4), guests=1)
        elif i == 5: front13(c, u, 'grey13', ft=7)
        elif i == 6: front13(c, u, 'april13', ft=0, roofsnow=0, snowfall=0, words='DO NOT DISTURB')
        elif i == 7: c.set_source_rgb(*rgb('20264A')); c.paint(); board13(c, 960, 540, 1500, words13(('NIGHT 3       ', 'SNOW     13 FT', 'LIFTS        0', 'GUESTS       4')), glow_=.3); chip13(c, ('1', '2', .7))
    stills(draw, range(8), sys.argv[1] if len(sys.argv) > 1 else 'out/snowinn.jpg', 4, .5)
