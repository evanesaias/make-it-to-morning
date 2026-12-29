"""Long 10, part 3: February 31, where nothing ever happened, so nothing is there. Only rails, and somebody who has been told to wait."""
from L10_b import *
NOHUD = {'v_card', 'v_flag', 'v_next', 'v_left', 'v_notjim'}
def dark10(c, t=0.0, x=960, y=520, a=1.0, col='1B2350'):
    """Nothing, but a phone can still show it."""
    c.save(); c.set_source_rgb(*rgb('04050E')); c.paint(); c.restore(); glow(c, x, y, 1150, rgb(col), .62 * a)
NOSE, JIMX, EDGE = 640, 830, 1620            # where the engine stands, where Jim stands, where the page ends (eleven feet behind him)
JS = 430
def jimstand10(c, t, x=JIMX, y=868, s=JS, face=-1, swing=None, hand=None, lit=1.0, lan=True, **k):
    """Jim with his lantern. swing: -1..1 across; hand: another place for his hand, in body heights."""
    h = hand or ((-.22 + .20 * swing, .10 - .05 * swing * swing) if swing is not None else (-.19, .14)); (backglow10(c, x + (h[0] if face < 0 else -h[0]) * s, y - s * (.56 - h[1]) + s * .09, s * .16, t, lit) if lan else None); r = p10(c, 'jim', x, y, s, t, facing=face, hands=((.15, .19), h) if face < 0 else ((-.15, .19), (-h[0], h[1])), **k); q = h if face < 0 else (-h[0], h[1]); p = (r['sh'][0] + q[0] * s, r['sh'][1] + q[1] * s); (lanternhand10(c, p, s * .16, t, lit) if lan else None); return p
def site10(c, t, things=None, nose=NOSE, v=0.0, lit=1.0, beam=.35, jim=True, dark=.93, edge=EDGE, extra=(), train=True, jk=None, cars=('coach', 'bag'), s=1.62, wide=1.0):
    """The end of the page: the train, Jim, eleven feet of rails, and then no more paper."""
    def th(c):
        if train: train10(c, nose, 838, s, t, v, beam=beam, lit=lit, cars=cars)
        if jim: jimstand10(c, t, **(jk or {}))
        if things: things(c)
    H_ = [(nose - 330, 560, 900 * wide, .95, .90 * lit)] if train and lit > .02 else []; H_ += [(JIMX - 60, 700, 760 * wide, .95, .97)] if jim else []; H_ += list(extra); G_ = [(JIMX - 90, 660, 520, .30)] if jim else []
    voidset10(c, t, th, H_, edge, dark, glows=G_)
def v_card(c, t, u, d):
    def bg(c): dark10(c, t, a=.8); train10(c, 820 + 60 * u, 780, .62, t, 4); glow(c, 520 + 60 * u, 700, 620, rgb('FFD98A'), .28)
    boxcard10(c, t, u, 31, bg, prev=lambda c: engprev(c), ink='4A4A72', white=True)
def engprev(c): eng(c, lambda c: sverige10(c, 171.0, 60))
def v_nothing(c, t, u, d):
    """The drawing ends."""
    q = A('n3a', 10) - .2; X = lerp(1650, -420, ease(ramp(u, .2, d - .5)) ** 1.0); dark10(c, t, 1100, 600)
    if X > -300:
        c.save(); R = random.Random(3); P = [(-60, -60), (X, -60)]; [P.append((X + (60 if i % 2 else -70) * R.uniform(.3, 1), i * 45)) for i in range(1, 25)]; P += [(-60, H + 60)]; poly(c, P); c.clip(); eng(c, lambda c: (sverige10(c, t, 700 + 400 * u / d), flakes10(c, t))); c.restore(); [line(c, [(X - R.uniform(20, 120), y), (X + R.uniform(20, 330) * R.random(), y + R.uniform(-4, 4))], R.uniform(2, 5), rgb('B9A27A'), R.uniform(.3, .9)) for y in range(14, 1080, 13)]
    for x in range(int(max(X, -40)) // 58 * 58, 1980, 58): k = clamp(1 - abs(x - 1250) / 900); (rr(c, x, 850, 34, 16, 4), fillc(c, 'A88A6E', .75 * k)) if x > X else None
    line(c, [(max(X, -20), 842), (1980, 842)], 8, rgb('C9CDE0'), .55); train10(c, 1180, 838, .86, t, 5); glow(c, 760, 700, 820, rgb('FFD98A'), .20); vignette(c, .5)
def v_rails(c, t, u, d):
    q = A('n3b', 6) - .2; far = 9.5 if t < q else lerp(9.5, 5.2, ease((t - q) / 1.2)); cabrails10(c, t, t * 2.6, 430, far=far, bright=1.25); cab10(c, t, .45)
def v_light(c, t, u, d):
    k = ramp(t, T_LIGHT, T_LIGHT + .25); s = 8 + 16 * (clamp((t - T_LIGHT) / (d - .6)) ** 1.6); cabrails10(c, t, t * 3.6, far=9.5, bright=1.05); (farlamp(c, 1060, 440, s, t, k) if k > 0 else None); cab10(c, t, .5); backs10(c, t, .74, 1010)
def v_side(c, t, u, d):
    """Their faces, and the light that goes over them."""
    q = A('n3c', 16) - .08; x = swing10(t); dark10(c, t, 960 + 500 * x, 420, 1.0, '3A3A6A')
    with light_('lamp10', .80 + .10 * abs(x)):
        with Look(c, 960, 560, eas(u, d, 1.0, 1.07)): b10(c, 'cond', 1310, 440, 185, t, mood='wide' if t < q else 'shock', look=(x, 0), hands=((-1.0, 3.2), (1.0, 3.2)), blink=0); bust(c, 620, 470, 180, t, mood='shock', look=(x, 0), hands=((-1.0, 3.2), (1.0, 3.2)), spark=1.0)
    screen(c, 960 + 760 * x, 420, 720, 'FFD890', .42); [line(c, [(a + 90 * k, -20), (a - 160 + 90 * k, H + 20)], 34, (1, 1, 1), .035) for a, k in ((500, 0), (1300, 1))]; label10(c, 'STOP', 960, 790, 130, popt(t, q, .2, 2.2), PAPER, 'E8354A', -.05)
def v_brake(c, t, u, d):
    """A mile."""
    v = 1 - ramp(t, T_BRAKE, T_HALT) ** 1.6; sh = 5 * v * (t > T_BRAKE); off = t * 900 if t < T_BRAKE else T_BRAKE * 900 + 900 * (t - T_BRAKE) * (.5 + .5 * v); dark10(c, t, 960, 760, .8, '4A3A5A')
    with light_('lamp10', .84), Look(c, 960 + sh * noise(t * 5), 560 + sh * noise(t * 5, 2), 1.02): c.rectangle(-80, 700, W + 200, 60); fl8(c, '3A3860'); track10(c, 880, t, off, 'A88A6E', 'C9CDE0', step=130, w=20); c.rectangle(-80, 300, W + 200, 330); fl8(c, CRIM); c.rectangle(-80, 300, W + 200, 70); fl8(c, CREM); [(c.rectangle(-80, y, W + 200, 16), fl8(c, GOLDL)) for y in (366, 470)]; line(c, [(-80, 630), (W + 80, 630)], 16, inkk()); [(disc(c, x, 730, 150), fs(c, '6A6890', 24), disc(c, x, 730, 66), fs(c, 'B9B8D4', 15), [line(c, [(x + math.cos(q + off / 150) * 70, 730 + math.sin(q + off / 150) * 70), (x + math.cos(q + off / 150) * 126, 730 + math.sin(q + off / 150) * 126)], 16, inkk(), .8) for q in [i * math.pi / 3 for i in range(6)]]) for x in (560, 960, 1360)]
    if t > T_BRAKE:
        R = random.Random(int(t * 30)); [(glow(c, x - 60, 872, 190, rgb('FFB04A'), .8 * v), [line(c, [(x - 30, 876), (x - 30 - R.uniform(60, 420), 876 - R.uniform(0, 170))], R.uniform(3, 7), rgb(R.choice(('FFE08A', 'FFF6D8', 'FF9A3C'))), .95 * v) for _ in range(int(16 * v) + 2)]) for x in (560, 960, 1360)]
    k = 1 - ramp(t, T_BRAKE, T_HALT) if t > T_BRAKE else 1; x0, w = 460, 1000; rr(c, x0 - 20, 150, w + 40, 60, 30); c.set_source_rgba(*INK, .9); c.fill(); rr(c, x0, 164, max(20, w * k), 32, 16); fillc(c, SUN if k > .25 else EMBER); label10(c, '1 MILE' if k > .995 else f'{int(5280 * k):,} FEET', 960, 266, 64, popt(t, A('n3d', 5) - .1), SUN)
def v_stop(c, t, u, d):
    q = T_HALT + .02; x = NOSE - 560 * max(0, (q - t) / .75) ** 1.7 if t < q else NOSE; sh = 6 * math.exp(-max(0, t - q) / .16) * (t >= q); 
    with Look(c, 960 + sh * noise(t * 7), eas(u, d, 560, 590) + sh, eas(u, d, 1.0, 1.12), box=(-400, -40, 2700, 1130)): site10(c, t, nose=x, v=6 if t < q else 0, beam=.9, jk=dict(swing=swing10(t) * (1 if t < q + .4 else max(0, 1 - (t - q - .4) * 1.4)), mood='grim' if t < q else 'calm', look=(-.9, 0), blink=bl(t)))
def v_edge(c, t, u, d):
    """What he was standing in front of."""
    q = A('n3d', 14); k = ease(ramp(t, q - .1, q + 1.3)); 
    with Look(c, lerp(960, 1370, k), lerp(600, 630, k), lerp(1.10, 1.16, k), box=(-400, -40, 2800, 1200)):
        site10(c, t, lambda c: None, beam=.8, jk=dict(mood='flat', look=(.9, 0) if k > .1 else (-.8, 0), blink=bl(t)), extra=[(EDGE - 60, 800, 620 * k + 10, .95, .9 * k)]); 
        for i in range(7): v = (u * .45 + i * .37) % 1.0; (c.save(), c.translate(EDGE + 30 + 24 * i + 40 * math.sin(u * 2 + i), 880 + 640 * v), c.rotate(u * 2 + i), c.rectangle(-9, -7, 18, 14), fillc(c, 'E9DFC9', .75 * k * (1 - v)), c.restore())
        if t > A('n3d', 15): kk = popt(t, A('n3d', 15)); line(c, [(JIMX + 110, 740), (EDGE, 740)], 8, SUN, min(1, kk)); [line(c, [(x, 716), (x, 764)], 8, SUN) for x in (JIMX + 110, EDGE)]; label10(c, '11 FEET', (JIMX + 110 + EDGE) / 2, 740, 60, kk, SUN)
def v_you(c, t, u, d):
    q = A('n3e', 5)
    def out(c): dark10(c, t, 1300, 700, .6); glow(c, 1500, 640, 380, SUN, .35)
    with light_('car10', .94), Look(c, eas(u, d, 900, 960), 560, eas(u, d, 1.0, 1.06), box=(0, 0, W, H)):
        cardoor10(c, t, out); b10(c, 'man', 260, 700, 105, t, mood='worry', look=(.8, 0)) if False else None; b10(c, 'wren', 330, 760, 105, t, mood='wide', look=(.9, -.1)); b10(c, 'cond', 1240, 430, 150, t, mood='calm' if t > q else 'worry', look=(-.9, .2), hands=((-1.0, 3.2), (1.0, 3.2)), blink=bl(t)); bust(c, 700, 560, 150, t, hands=((-1.0, 3.2), (1.45, 1.2)), bends=(1, 1), mood='calm' if t < q + .3 else 'shock', look=(.9, -.2) if t < q + .7 else (0, .8), blink=bl(t, 1)); lanternhand10(c, (700 + 1.45 * 150, 560 + 1.2 * 150 + 16), 92, t)
        if t > q - .1: label10(c, 'LANTERN', 1080, 860, 50, popt(t, A('n3e', 10)), SUN) if False else None
def v_down(c, t, u, d):
    k = ease(ramp(u, .15, .95)); dark10(c, t, 700, 600, .8)
    def th(c): car10(c, 'coach', -640, 838, 1.9, t, open_=1.0); X = -640 + 816 * 1.9; glow(c, X, 640, 330, rgb('FFE0A0'), .5); c.save(); c.rectangle(X - 86, 300, 172, 392); c.clip(); b10(c, 'cond', X, 520, 66, t, mood='calm', look=(.6, .5), hands=((-1.0, 3.0), (1.0, 3.0)), blink=bl(t)); c.restore(); [(rr(c, X - 84 + 22 * i, 716 + 44 * i, 180, 18, 5), fs(c, '9A98B8', 7)) for i in range(3)]; himlan10(c, lerp(X + 40, X + 330, k), lerp(770, 868, k) - 60 * math.sin(math.pi * k), 400, t, mood='calm', look=(.9, 0))
    with Look(c, eas(u, d, 960, 1030), 580, eas(u, d, 1.05, 1.12), box=(-300, 0, 2400, 1130)): voidset10(c, t, th, [(900, 620, 900, .95, .95), (1250, 700, 620, .95, .9)], None, .93, glows=[(1250, 680, 420, .3)])
def v_jim(c, t, u, d):
    q = A('n3f', 10) - .15
    with Look(c, *((eas(u, q - (t - u), 960, 900), 610, eas(u, q - (t - u), 1.22, 1.45)) if t < q else (lerp(820, 760, ease((t - q) / 1.2)), 600, 1.30)), box=(-400, -40, 2800, 1130)): site10(c, t, lambda c: himlan10(c, 1090, 868, 400, t, face=-1, mood='shock' if t < q else 'calm', look=(-.9, 0), blink=bl(t, 2)), jk=dict(mood='soft', look=(-.9, -.1) if t > q else (.8, 0), blink=bl(t)), extra=[(1090, 700, 480, .95, .9)], beam=.5)
def v_back(c, t, u, d):
    dark10(c, t, 960, 480, 1.0, '3A3050')
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.10)): b10(c, 'jim', 960, 440, 230, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='wet', talk=talk('j1', t), look=(-.35, 0), blink=bl(t)); glow(c, 1380, 900, 500, SUN, .35)
def v_lie(c, t, u, d):
    """The first one: yeah, we came back."""
    q = A('n3g', 8); y = A('n3g', 10); dark10(c, t, 960, 480, 1.0, '2A3468'); n = .10 * max(0, math.sin((t - y) * 9)) * (y < t < y + .7)
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.08)): b10(c, 'jim', 1430, 470, 180, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='wet' if t < A('n3g', 11) else 'happy', look=(-.9, 0), blink=bl(t, 1)); bust(c, 640, 480 + 90 * n, 205, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='shock' if t < q - .4 else 'sad' if t < y - .1 else 'happy' if t > A('n3g', 11) else 'calm', look=(.9, 0) if t < q - 1.0 or t > q - .1 else (-.9, -.2), blink=bl(t))
def paperbg(c): c.rectangle(0, 0, W, H); fillc(c, 'F4EAD4'); [(line(c, [(x, 0), (x, H)], 7, rgb('D9CBB0'))) for x in (90, 1830)]; line(c, [(0, 96), (W, 96)], 7, rgb('D9CBB0'))
def v_flag(c, t, u, d):
    """What a flagman does."""
    paperbg(c); a = A('n3h', 13); b = A('n3h', 18); k = ease(ramp(t, a, b + .5)); x = lerp(1190, 430, k); on = popt(t, S0('n3h') + .05)
    with light_('dawn10', 1.0):
        track10(c, 760, t, 0, '8A6A5A', '9A98B8', 60, 1860); train10(c, 2360, 760, .70, t, 0, cars=('obs', 'sleep'), beam=0, lit=1); himjim = t < a - .2
        if himjim: p10(c, 'jim', 960, 780, 420 * on + 1, t, mood='calm', hands=((-.15, .19), (.19, .10))); lanternhand10(c, (960 + .19 * 420, 780 - 420 * .56 + 42), 66, t); label10(c, 'JIM', 960, 880 - 10, 60, popt(t, A('n3h', 2)), PAPER) if t > A('n3h', 2) and t < A('n3h', 5) else label10(c, 'FLAGMAN', 960, 870, 60, popt(t, A('n3h', 5)), SUN) if t > A('n3h', 5) else None
        else:
            p = t * 9 * (k < 1); r = p10(c, 'jim', x, 780, 330, t, facing=-1, feet=((.12 * math.cos(p), -.05 * max(0, math.sin(p))), (-.12 * math.cos(p), -.05 * max(0, -math.sin(p)))) if k < 1 else None, hands=((.15, .19), (-.19, .12)), mood='grim'); lanternhand10(c, (r['sh'][0] - .19 * 330, r['sh'][1] + .12 * 330), 52, t)
            if k > .05: line(c, [(x + 90, 880), (1200, 880)], 9, INK); [line(c, [(q, 858), (q, 902)], 9, INK) for q in (x + 90, 1200)]; label10(c, '1 MILE', (x + 90 + 1200) / 2, 880, 56, popt(t, b - .1), SUN)
        exc = popt(t, A('n3h', 9) - .1) * (t < A('n3h', 14)); (text(c, '!', 1500, 470, 170 * exc, rgb('E8354A'), stroke=12) if exc > .02 else None)
def v_next(c, t, u, d):
    paperbg(c); a, b, g = A('n3h', 25), A('n3h', 37), A('n3h', 42)
    with light_('dawn10', 1.0):
        if t < b - .35:
            q = ramp(t, t - u, a + 1.35); x = lerp(-60, 610, out_cubic(q)); track10(c, 760, t, 0, '8A6A5A', '9A98B8', 60, 1860); train10(c, x, 760, .70, t, 7 * (1 - q), beam=.9, num='31'); train10(c, 2560, 760, .70, t, 0, cars=('obs', 'sleep'), beam=0); sw = math.sin(t * 6.2) * (1 - ramp(t, a + 1.3, a + 1.7)); r = p10(c, 'jim', 800, 800, 330, t, facing=-1, hands=((.15, .19), (-.22 + .20 * sw, .06)), mood='grim' if q < 1 else 'calm', look=(-.9, 0)); lanternhand10(c, (r['sh'][0] + (-.22 + .20 * sw) * 330, r['sh'][1] + .06 * 330), 52, t)
        else:
            k1, k2, k3 = popt(t, b - .3), popt(t, g - .25), popt(t, g - .05)
            for x, k in ((520, k1), (1400, k3)):
                if k > .02:
                    with At(c, x, 470, k): rr(c, -330, -270, 660, 540, 40); fs(c, 'FFFFFF', 14)
            if k1 > .02:
                with At(c, 520, 470, k1): c.save(); rr(c, -318, -258, 636, 516, 32); c.clip(); nose10(c, -110, 200, .62, t, beam=.4, halo=.5, num='31'); c.restore(); r = p10(c, 'jim', 190, 210, 330, t, facing=-1, mood='calm', hands=((.15, .19), (-.24, -.02)))
            if k2 > .02: text(c, 'OR', 960, 510, 110 * k2, rgb('E8354A'), stroke=0)
            if k3 > .02:
                with At(c, 1400, 470, k3): whistle10(c, 0, 90, 1.0, t, on=t > A('n3h', 43))
def whistle10(c, x, y, s, t, on=False, n=4, full=99.0):
    """The whistle on the roof of the engine, and four long ones. full: how many of them have sounded."""
    with At(c, x, y, s):
        rr(c, -60, 60, 120, 70, 10); fs(c, '6A6890', 11); [(rr(c, -72 + 38 * i, -70 - 14 * i, 32, 134 + 14 * i, 14), fs(c, 'F2C14E', 9), c.rectangle(-66 + 38 * i, 22, 20, 14), fillc(c, inkk())) for i in range(4)]
        if on: [(oval(c, -30 + 40 * math.sin(i * 2 + t * 3), -110 - 34 * i, 26 + 7 * i, 20 + 5 * i), fillc(c, (.75, .78, .88), .55 * (1 - i / 5))) for i in range(4)]
        for i in range(n): k = clamp(full - i); rr(c, -270 + 140 * i, -236, 120, 34, 17); c.set_source_rgba(*INK, .9); c.set_line_width(8); c.stroke(); (rr(c, -270 + 140 * i, -236, max(.01, 120 * k), 34, 17), fs(c, 'E8503A', 8)) if k > .04 else None
def v_law(c, t, u, d):
    k = popt(t, A('n3h', 50) - .1, .22, 2.4); y = lerp(1300, 520, out_back(clamp(u / .45), 1.0))
    with light_('car10', 1.0):
        c.rectangle(0, 0, W, H); fl8(c, '8A5A42'); [line(c, [(0, 150 * i), (W, 150 * i + 30)], 6, inkk(), .25) for i in range(8)]; c.save(); c.translate(960, y); c.rotate(-.03); [(rr(c, x, -400, 700, 800, 8), fs(c, 'FFFAF0', 13)) for x in (-705, 5)]; [line(c, [(-640, -300 + 58 * i), (-90 - (i * 83) % 150, -300 + 58 * i)], 13, Q('C9C2D4')) for i in range(12)]
        text(c, '49 CFR', 355, -270, 92, Q('3A3558')); text(c, '218.37', 355, -170, 92, Q('3A3558')); rr(c, 60, -110, 590, 300, 14); fillc(c, SUN, .45); [text(c, s_, 90, -40 + 62 * i, 46, Q('3A3558'), align='l') for i, s_ in enumerate(('"...until he has', 'stopped the', 'approaching train', 'or is recalled."'))]; [line(c, [(70, 240 + 50 * i), (600 - (i * 97) % 160, 240 + 50 * i)], 13, Q('C9C2D4')) for i in range(3)]; c.restore()
        (stamp10(c, 'STILL THE LAW', 600, 470, k) if k > .02 else None)
def stamp10(c, s, x, y, k, col='E8354A', rot=-.16, size=104):
    with At(c, x, y, k, rot): w = tw(s, size) + 70; rr(c, -w / 2, -size * .78, w, size * 1.5, 18); c.set_source_rgba(*rgb('FFFAF0'), .75); c.fill_preserve(); c.set_source_rgb(*rgb(col)); c.set_line_width(13); c.stroke(); text(c, s, 0, size * .34, size, rgb(col))
def dusk52(c, t, things, dx=0.0):
    """February 29, 1952: that day was open."""
    with light_('dusk52'):
        c.save(); c.translate(-900, 0); vgrad(c, tuple(zip((0, .4, .75, 1), OC['dusk52']['sky'])), 0, 700, 4000, 760); c.restore(); hills10(c, 'dusk52', 560, 60, 13, Q('6A5284'), -900, 2900); hills10(c, 'dusk52', 650, 34, 6, Q('57466F'), -900, 2900); c.rectangle(-900, 700, 4000, 600); fl8(c, '7A6A72'); [bare10(c, x - dx * .5, 740, s, i, '3A2E52') for i, (x, s) in enumerate(((260, 260), (1500, 300), (1800, 210)))]; track10(c, 838, t, dx, '5A4A5A', '9A98B8', -900, 2900); things(c); c.rectangle(-900, 890, 4000, 400); fl8(c, '6A5A66')
def v_donkey(c, t, u, d):
    q = A('j2', 7) - .15; k = clamp((t - q) / 1.6)
    def th(c):
        train10(c, 1130, 838, 1.10, t, 0, beam=.7, cars=('obs',)); donkey10(c, 1420, 905, 340, t, face=-1); 
        if t > q: p = t * 9; x = lerp(620, -300, k); r = p10(c, 'jim', x, 915, 330, t, facing=-1, feet=((.12 * math.cos(p), -.05 * max(0, math.sin(p))), (-.12 * math.cos(p), -.05 * max(0, -math.sin(p)))), hands=((.15, .19), (-.19, .12)), mood='calm'); lanternhand10(c, (r['sh'][0] - .19 * 330, r['sh'][1] + .12 * 330), 54, t)
    with Look(c, lerp(1060, 700, ease(ramp(t, q - .2, q + .9))), 600, 1.16, box=(-700, -20, 2600, 1130)): dusk52(c, t, th)
    if t < q - .1: bubble10(c, 1210, 300, 330, 150, (1330, 470), popt(t, A('j2', 3), .22)); text(c, 'NO.', 1210, 338, 104 * max(.01, popt(t, A('j2', 3) + .05)), INK)
def v_four(c, t, u, d):
    """Four long ones. He has not heard them yet."""
    q = A('j2', 14); h = A('j2', 25); dark10(c, t, 760, 480, 1.0, '3A3050')
    with light_('lamp10', .96), Look(c, 960, 540, eas(u, d, 1.0, 1.06)):
        ear = ease(ramp(t, h - .2, h + .2)); b10(c, 'jim', 660, 500, 190, t, hands=((-1.0, 3.2), (lerp(1.05, 1.55, ear), lerp(3.2, .05, ear))), bends=(1, -1), mood='calm' if t < h else 'soft', talk=talk('j2', t), look=(.5, -.5) if t > h else (.2, 0), blink=bl(t)); bust(c, 1520, 690, 125, t, hands=((-1.0, 3.2), (1.0, 3.2)), look=(-.8, -.3), mood='calm' if t < h else 'sad', blink=bl(t, 1))
        for i in range(4):
            k = popt(t, q + .10 + .16 * i, .2); x = 1010 + 200 * i
            if k > .02: c.save(); c.translate(x, 260); c.scale(k, k); rr(c, -84, -26, 168, 52, 26); c.set_source_rgba(1, 1, 1, .16); c.fill_preserve(); c.set_source_rgb(*SUN); c.set_line_width(9); c.set_dash([20, 14]); c.stroke(); c.set_dash([]); c.restore()
def v_long(c, t, u, d):
    """Side by side at the end of the page."""
    q = S0('j3')
    def th(c): himlan10(c, 1110, 868, 390, t, face=-1, mood='calm', look=(-.9, -.1), talk=0, blink=bl(t, 1))
    if t < q - .1:
        with Look(c, eas(u, d, 960, 990), 610, 1.36, box=(-400, -40, 2800, 1130)): site10(c, t, th, jk=dict(face=1, mood='calm', look=(.9, 0), blink=bl(t), x=870), extra=[(1110, 700, 480, .95, .9)], beam=.3)
    else:
        dark10(c, t, 960, 480, 1.0, '3A3050')
        with light_('lamp10', .97), Look(c, 960, 540, 1.0 + .03 * (t - q)): b10(c, 'jim', 960, 460, 215, t, hands=((-1.0, 3.2), (1.62, .60)), bends=(1, 1), mood='happy' if t < A('j3', 2) else 'calm', talk=talk('j3', t), look=(-.2, 0), blink=bl(t)); label10(c, '2 DAYS', 1500, 300, 96, popt(t, A('j3', 0)), SUN, rot=.04)
def v_paper(c, t, u, d):
    q = A('n3j', 6) - .1; dark10(c, t, 960, 480, 1.0, '3A3050'); k = ease(ramp(t, q - .5, q)); 
    with light_('lamp10', .96), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        b10(c, 'jim', 700, -250, 420, t, hands=(None, None)); rr(c, 870, 690, 330, 420, 20); fs(c, mix(rgb('3A4668'), INK, .10), 16); c.save(); c.translate(1035, lerp(640, 470, k)); c.rotate(.05); s = lerp(.9, 1.45, k); c.scale(s, s); rr(c, -175, -190, 350, 400, 6); fs(c, 'E9DFC4', 11); text(c, 'THE MORNING STAR', 0, -136, 36, Q('3A3558')); line(c, [(-160, -118), (160, -118)], 5, inkk()); text(c, 'FEB 28', -84, -72, 40, Q('3A3558')); text(c, '1952', 88, -72, 56, Q('B8344A')); line(c, [(-160, -50), (160, -50)], 5, inkk()); rr(c, -160, -30, 150, 120, 4); fl8(c, 'A89A8A'); [line(c, [(10, -20 + 22 * i), (155 - (i * 37) % 40, -20 + 22 * i)], 7, Q('9A8E7E')) for i in range(6)]; [line(c, [(-155, 110 + 22 * i), (155 - (i * 53) % 60, 110 + 22 * i)], 7, Q('9A8E7E')) for i in range(4)]; c.restore()
        rr(c, 850, 800, 370, 400, 20); fs(c, '3A4668', 16); line(c, [(850, 850), (1220, 850)], 9, inkk(), .7); (starflash10(c, 1200, 390, 80 * (1 - ramp(t, q, q + .6))) if t > q else None)
def feb52(c, x, y, w, t=0.0, fill=None, extra=None, hand=None, dark=0.0): page10(c, x, y, w, t, 'FEBRUARY', '1952', first=5, n=29, fill=fill, extra=extra, hand=hand, dark=dark, xs=0)
def v_left(c, t, u, d):
    """The donkey left, the train left, and somebody turned the page."""
    a, b, g = A('n3k', 1), A('n3k', 4), A('n3k', 10) - .25; w = 1700; fx, fy = 110, -470; bx, by = box10(29, 5, w); q = w / 7
    def day(c, bw, bh):
        with light_('dusk52'):
            vgrad(c, tuple(zip((0, .5, 1), ('2A2A5C', '8A5A86', 'F2B07A'))), -bh / 2, bh / 3, bw, bh) if False else None; g_ = cairo.LinearGradient(0, -bh / 2, 0, bh / 3); [g_.add_color_stop_rgb(p, *rgb(col)) for p, col in ((0, '2A2A5C'), (.6, '8A5A86'), (1, 'F2B07A'))]; c.set_source(g_); c.paint(); c.rectangle(-bw, bh * .30, bw * 2, bh); fl8(c, '6A5A66'); v = clamp((t - a) / .9); donkey10(c, 70 + 90 * v, bh * .40, 62, t, face=1) if v < 1 else None; v2 = clamp((t - b) / .9) ** 1.4; train10(c, 40 + 330 * v2, bh * .36, .17, t, 6 * (v2 > 0), cars=('obs', 'sleep')); r = p10(c, 'jim', -86, bh * .42, 60, t, facing=-1, mood='calm'); glow(c, -100, bh * .22, 40, SUN, .8)
    f = lambda c: (pagewall(c, 'C9AE86'), feb52(c, fx, fy, w, t, fill={29: day}))
    def mar(c): pagewall(c, 'C9AE86'); page10(c, fx, fy + 380, w, t, 'MARCH', '1952', first=6, n=31, rows=6)
    with light_('car10'), Look(c, eas(u, d, fx + bx - 150, fx + bx - 330), eas(u, d, fy + by - 40, fy + by - 120), eas(u, d, 2.3, 1.35)):
        k = clamp((t - g) / .95)
        if k <= 0: f(c)
        else: h = pageh10(w); e = ease(k); peel10(c, f, mar, (fx + w, fy + h), (lerp(fx + w, fx - w * 1.4, e), lerp(fy + h, fy - h * .9, e)), page=((-1200, fy - 400), (fx + w, fy - 400), (fx + w, fy + h), (-1200, fy + h)))
def v_notjim(c, t, u, d):
    """But not for Jim: under the page he goes on from box to box."""
    a, b = A('n3k', 23) - .1, A('n3k', 29) - .1; k1, k2 = ease(ramp(t, a - .25, a + .40)), ease(ramp(t, b - .25, b + .40)); q = 760; x = 960 + q * (k1 + k2); y = 560; dark10(c, t, 960, 600, 1.0, '20284E')
    with Look(c, x - 60 * (1 - u / d) + 40, 540, eas(u, d, 1.0, 1.06)):
        for i, n in enumerate((28, 29, 30, 31, 32)):
            X = 960 + q * (i - 1); c.rectangle(X - q / 2, 250, q, 610); c.set_source_rgba(*rgb('8A92C4'), .055); c.fill_preserve(); c.set_source_rgba(*rgb('8A92C4'), .55); c.set_line_width(9); c.stroke(); k = 1 if n <= 29 else ramp(t, a - .1, a + .5) if n == 30 else ramp(t, b - .1, b + .5) if n == 31 else 0; (num10(c, str(n), X - 320, 300, 190, k, rgb('8A92C4')) if k > 0 else None)
        glow(c, x + 60, y + 120, 620, rgb('FFD98A'), .42); p = t * 9 * (0 < k1 < 1 or 0 < k2 < 1)
        with light_('lamp10', .95): r = p10(c, 'jim', x + 60, 846, 420, t, feet=((.12 * math.cos(p), -.04 * max(0, math.sin(p))), (-.12 * math.cos(p), -.04 * max(0, -math.sin(p)))) if p else None, hands=((-.15, .19), (.19, .12)), mood='soft', look=(.7, 0), blink=bl(t)); lanternhand10(c, (r['sh'][0] + .19 * 420, r['sh'][1] + .12 * 420), 66, t)
    c.rectangle(-20, -20, W + 40, 150); g = cairo.LinearGradient(0, 0, 0, 130); g.add_color_stop_rgb(0, *rgb('B9AC94')); g.add_color_stop_rgb(1, *rgb('7E735F')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.rectangle(0, 134, W, 60); g = cairo.LinearGradient(0, 134, 0, 194); g.add_color_stop_rgba(0, 0, 0, 0, .6); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.fill(); c.save(); c.translate(960, 92); c.scale(-1, 1); text(c, 'MARCH 1952', 0, 0, 74, mix(rgb('7E735F'), rgb('3A3040'), .35)); c.restore()
def v_75(c, t, u, d):
    q = A('n3k', 38) - .1; n = A('n3k', 41) - .55; dark10(c, t, 960, 480, 1.0, '3A3050')
    with light_('lamp10', .95), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        b10(c, 'jim', 520, 500, 175, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='happy' if t < q else 'calm', look=(.6, 0), blink=bl(t)); bust(c, 1400, 500, 175, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < q else 'sad', look=(-.7, 0) if t < q + 1.4 else (0, .5), blink=bl(t, 1)); label10(c, '2 DAYS', 520, 220, 92, popt(t, A('n3k', 35)), SUN)
        if t > q + .3: y = int(lerp(1952, 2027, ease(ramp(t, q + .3, n + .5)))); done = t > n + .5; label10(c, f'{y}' if not done else '75 YEARS', 1400, 220, 92 if not done else 92 * (1 + .12 * math.exp(-(t - n - .5) / .12)), 1.0, PAPER if not done else rgb('FF8A7A'))
FACTS = [(A('n3c', 11), S1('n3c') + .2, 'Railroad operating rules'), (A('n3d', 1), T_BRAKE + 1.6, 'U.S. Department of Transportation')]
SHOTS_C = [(CS[3], v_card), (A('n3a', 2) - .10, v_nothing), (S0('n3b') - .14, v_rails), (S0('n3c') - .14, v_light), (A('n3c', 8) - .14, v_side), (S0('n3d') - .14, v_brake), (T_HALT - .62, v_stop), (A('n3d', 13) - .14, v_edge), (S0('n3e') - .14, v_you), (A('n3e', 11) - .14, v_down), (S0('n3f') - .14, v_jim), (S0('j1') - .12, v_back), (S0('n3g') - .16, v_lie), (S0('n3h') - .14, v_flag), (A('n3h', 24) - .14, v_next), (A('n3h', 45) - .16, v_law), (S0('j2') - .14, v_donkey), (A('j2', 14) - .16, v_four), (S0('n3i') - .14, v_long), (S0('n3j') - .14, v_paper), (S0('n3k') - .14, v_left), (A('n3k', 14) - .14, v_notjim), (A('n3k', 30) - .14, v_75)]
