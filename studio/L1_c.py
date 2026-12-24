"""Long 1, last part: nights six and seven, and the morning the road opens."""
from L1_base import *
from mountain import drifts
from L1_a import card, zzz, frost_corner, lump, lantern_holes, page5, nightpage, slots, pan_
from L1_b import stove_top, s_two

# ---------------- night six ----------------
def s_cold6(c, t, u, d):
    k = ease(ramp(t, A('n6a', 6), A('n6a', 12) + .1)); blit(c, peaks('clear'), -190, -80); P = TOP['clear']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((250, 760, 420), (90, 840, 560), (1700, 770, 460), (1850, 880, 640)))]; moon(c, 1330, 210, 62)
    for i in range(7): v = (t * .16 + i / 7) % 1; line(c, [(620 + i * 130 + 18 * math.sin(t + i + v * 5), 720 - 520 * v + 20 * j) for j in range(-3, 4)], 9, rgb('FF9A68'), .55 * (1 - v) * min(1, v * 6))      # the heat that leaves for the stars
    thermo(c, 960, 830, 600, lerp(.55, .06, k)); v = lerp(12, -18, k); stamp(c, f'{int(round(v))}°F'.replace('-', '−'), 1240, 560, 130, 1, mix(SUN, rgb('8FD0FF'), k), 0)
    frost(c, -40, -40, W + 80, H + 80, .9 * k, 8); fact_tag(c, t, A('n6a', 6), S1('n6a'), 'NATIONAL WEATHER SERVICE'); vignette(c, .45, (.02, .06, .22))
def s_empty(c, t, u, d):
    with Look(c, 1400, 640, 2.0 + .10 * u / d): room(c, t, 'clear', 0, 0, 0, True, True, dark=.52, logs=0, snowing=0, sdoor=1, holes=[(1300, 660, 520, .9, .7)], actors=lambda c: he(c, 1190, 960, 500, mood='sad', look=(.8, .3), crouch=.35, lean=.12, hands=((.10, .14), (.24, .12)))); breath(c, 1330, 700, 70, t, 2.0, .4)
    vignette(c, .58)
def s_grill(c, t, u, d):
    with Look(c, CX, 560, 1.05 + .08 * ease(u / d)):
        blit(c, once(('shed',), W, H, lambda q: (logwall(q, W, -80, 830, 118, ('5B4A66', '64526F', '53435E'), 6), planks(q, W, 830, H, '4A3D55', 960, 8)))); [line(c, [(x, 210), (x, 470)], 15, INK) or line(c, [(x, 210), (x, 470)], 7, rgb('C98A4B')) for x in (330, 420)]; rr(c, 290, 440, 80, 110, 10); fill_stroke(c, rgb('8E97C4'), 11); [line(c, [(390 + i * 15, 470), (390 + i * 15, 540)], 9, INK) for i in range(5)]
        rr(c, 1400, 560, 330, 270, 14); fill_stroke(c, rgb('7A5A4A'), 15); [line(c, [(1410, 625 + i * 66), (1720, 625 + i * 66)], 8, INK, .7) for i in range(3)]; text(c, 'STUFF', 1565, 720, 74, PAPER, stroke=9)
        k = ease(ramp(t, A('q6', 4) - .1, A('q6', 6))); night(c, .60, [(900, 560, 640, .7, .4 + .6 * k)]); grill(c, 900, 860, 540, 0, 0, t)
        if t > A('q6', 5): rr(c, 1130, 700, 250, 170, 20); fill_stroke(c, rgb('3A3F62'), 13); text(c, 'CHAR', 1255, 780, 62, PAPER); text(c, 'COAL', 1255, 838, 62, PAPER)
        lantern(c, 520, 800, 130); glow(c, 520, 800, 420, SUN, .30 * flick(t))
    vignette(c, .5)
def p_gk(c, t): c.save(); c.translate(-760, -430); c.scale(.80, .80); kitchen(c, t, 0, 0, 0, 'clear', dark=.30, snowing=0, actors=lambda c: grill(c, 900, 990, 420, .8, 1, t)); c.restore()
def p_gb(c, t):
    c.rectangle(-420, -300, 840, 620); fillc(c, '4E7C96'); [line(c, [(-420 + i * 62, -300), (-420 + i * 62, 130)], 4, INK, .22) for i in range(14)]; [line(c, [(-420, -300 + i * 62), (420, -300 + i * 62)], 4, INK, .22) for i in range(8)]; c.rectangle(-420, 130, 840, 200); fillc(c, '3A5468'); line(c, [(-420, 130), (420, 130)], 11, INK)
    rr(c, -350, -30, 330, 200, 60); fill_stroke(c, PAPER, 14); rr(c, -370, -46, 370, 40, 18); fill_stroke(c, PAPER, 13); rr(c, 230, 20, 130, 150, 30); fill_stroke(c, PAPER, 13); rr(c, 220, -4, 150, 34, 14); fill_stroke(c, PAPER, 12); rr(c, 250, -110, 90, 110, 12); fill_stroke(c, PAPER, 12); rr(c, 60, -230, 150, 180, 20); fill_stroke(c, rgb('BFE1FA'), 13); grill(c, 90, 232, 300, .8, 1, t); c.rectangle(-420, -300, 840, 620); fillc(c, INK, .16)
def s_q6(c, t, u, d):
    te = S0('a6'); vgrad(c, [(0, '141A4C'), (1, '2A2350')]); duel(c, t, S0('q6') + 2.0 if 0 else A('q6', 7) - .08, A('q6', 12) - .1, S1('q6') + .05, te, -1, (p_gk, p_gb), ('KITCHEN', 'BATHROOM')); stamp(c, 'NEITHER', CX, 486, 200, t - te - .05, EMBER, -.05) if t > te else None; vignette(c, .4)
def co_(c, x, y, s, a):
    for dx, r, col, ch in ((-.62, .74, rgb('3B4066'), 'C'), (.66, .86, rgb('E8354A'), 'O')): c.arc(x + dx * s, y, r * s, 0, 2 * math.pi); fillc(c, INK, a); c.arc(x + dx * s, y, r * s - s * .16, 0, 2 * math.pi); fillc(c, col, a); c.select_font_face('Lilita One'); c.set_font_size(s * .95); c.set_source_rgba(1, 1, 1, a); c.move_to(x + dx * s - s * .27, y + s * .33); c.show_text(ch)
def s_co(c, t, u, d):
    """Carbon monoxide: there, then gone from sight, then everywhere."""
    see, sm, kill = A('a6', 6) - .05, A('a6', 10) - .05, A('a6', 14) - .05; vis = (1 - ease((t - see - .35) / .35)) if t < kill else ease((t - kill) / .5); dz = ease(ramp(t, kill, S1('a6') + .2))
    with Look(c, 1290 + 10 * math.sin(t * 1.4) * dz, 620, 1.30 + .06 * u / d, rot=.022 * math.sin(t * 1.5) * dz):
        def act(c): he(c, 1010, 955, 540, mood='calm' if t < sm else ('smug' if t < kill else 'woozy'), look=(.8 * math.sin(t * 2.6), 0), tilt=.16 * dz + (.06 * math.sin(t * 12) if sm < t < kill else 0), hands=((-.13, .19), (.13, .19))); grill(c, 1330, 975, 340, .7, 1, t)
        room(c, t, 'clear', 0, 0, 0, True, True, dark=.38, snowing=0, tbl=False, actors=act, holes=[(1330, 760, 480, .9, .8)])
    for i in range(12): v = (t * .13 + i / 12) % 1; co_(c, 150 + (i * 397) % 1640 + 40 * math.sin(t * 1.1 + i), 860 - 700 * v, 46, vis * .95 * min(1, 5 * v, 5 * (1 - v)))
    if see < t < sm: k = out_back((t - see) / .25, 1.6); bubble(c, 420, 270, 440 * k, 160 * k, (120, 70)); text(c, 'looks fine?', 420, 292, 66 * k, INK)
    if sm < t < kill: k = out_back((t - sm) / .25, 1.6); bubble(c, 420, 270, 440 * k, 160 * k, (120, 70)); text(c, 'smells fine?', 420, 292, 66 * k, INK)
    g = cairo.LinearGradient(0, lerp(H, 200, dz), 0, H); g.add_color_stop_rgba(0, .6, .1, .15, 0); g.add_color_stop_rgba(1, .6, .1, .15, .45 * dz); c.set_source(g); c.paint(); fact_tag(c, t, A('a6', 1), S1('a6') + .3, 'CPSC'); vignette(c, .5 + .2 * dz)
def s_table(c, t, u, d):
    tb = A('n6b', 9) - .1; no = A('n6b', 12) - .05; fu = ease(ramp(t, A('n6b', 14), A('n6b', 18) + .1)); k = ease(ramp(t, tb - .5, tb + .1))
    with Look(c, lerp(1500, 990, k), lerp(600, 680, k), lerp(1.22, 1.85, k)):
        def act(c):
            for i in range(15): v = (t * .42 + i / 15) % 1; puff(c, 990 + 170 * math.sin(i * 2.4) + 30 * math.sin(t * 2 + i), 690 - 330 * v, 26 + 62 * v, (.48, .74, .30), .42 * fu * (1 - v))
        room(c, t, 'clear', 0, 0, 0, True, True, dark=.60, snowing=0, actors=act, holes=[(lerp(1500, 990, k), 780, 460, .55, 1)])
    head(c, 330, 800, 190, mood='smug' if t < no else 'sad', look=(.9, -.1 + .1 * math.sin(t * 2)), halo=False); (stamp(c, 'PAINTED', 1330, 330, 120, t - no, EMBER, .05), cross_(c, 1040, 600, 120, out_back((t - no - .25) / .2, 2)) if t > no + .25 else None) if t > no else None
    fact_tag(c, t, A('n6b', 13), S1('n6b'), 'EPA', 1500, 872); vignette(c, .55)
def bunkroom(c, t, slats=6, sad=0.0, dark=.40, actors=None, hole=(960, 560, 760)):
    blit(c, once(('bunkroom',), W, H, lambda q: (logwall(q, W, -80, 830, 96, seed=12), planks(q, W, 830, H, '6B4440', 960, 8), q.rectangle(-20, -80, W + 40, 130), fillc(q, '5A3231'), line(q, [(-20, 50), (W + 20, 50)], 12, INK))))
    bunk(c, 960, 930, 760, slats, sad); actors(c) if actors else None; night(c, dark, [(*hole, .75)])
def s_bunk(c, t, u, d):
    k = ease(u / d)
    with Look(c, CX, 560, 1.02 + .06 * k, box=KITCHEN_BOX): bunkroom(c, t); glow(c, 960, 500, 620, SUN_L, .20)
    for i, (s, a) in enumerate((('BARE PINE', A('n6b', 22)), ('NO PAINT', A('n6b', 24)), ('NO GLUE', A('n6b', 26)))):
        if t > a - .06: q = out_back((t - a + .06) / .25, 1.7); x, y = 1610, 300 + i * 150; c.save(); c.translate(x, y); c.scale(max(.02, q), max(.02, q)); rr(c, -230, -56, 460, 112, 50); fill_stroke(c, PAPER, 12); text(c, s, 40, 21, 60, INK); c.restore(); tick_(c, x - 176, y, 40, q)
    fact_tag(c, t, A('n6b', 13), S1('n6b') + .3, 'EPA'); vignette(c, .5)
def s_sorry(c, t, u, d):
    go = S1('n6c') + .1; k = max(0, t - go); sx = 60 * math.sin(k * 16) if t > go else 0
    with Look(c, 960, 600, 1.18 + .05 * u / d):
        def act(c): he(c, 560, 985, 560, mood='sad' if t < go else 'scared', look=(.8, 0), hands=((.13, .06), (.26 + sx / 2400, .02)), lean=.10); saw(c, 560 + .26 * 560 + 26 + sx, 985 - 560 * .56 + .02 * 560, .92, .02); [puff(c, 960 + 60 * math.sin(i * 2) - 150 * ((k * 2 + i / 8) % 1), 690 + 150 * ((k * 2 + i / 8) % 1), 7, rgb('F3D2A8'), .9) for i in range(8)] if t > go else None
        bunkroom(c, t, 6, 1, .30, act)
    if t > go: [text(c, 'krrsh', 1210 + 60 * i, 420 - 90 * i, 64, PAPER, stroke=9) for i in range(2) if int(k * 5) % 2 == i]
    vignette(c, .5)
def s_drag(c, t, u, d):
    k = ease(u / d); x = lerp(2000, 1330, k)
    with Look(c, lerp(1760, 1400, k), 640, 1.35):
        def act(c): c.save(); c.translate(x + 310, 890 + 6 * math.sin(t * 12)); c.rotate(-.16); c.scale(1.12, 1.35); rr(c, -230, -56, 520, 84, 34); fill_stroke(c, rgb('F4F0FF'), 13); [line(c, [(-190 + i * 76, -48), (-190 + i * 76, 20)], 5, rgb('9DB4DC')) for i in range(7)]; c.restore(); he(c, x, 960, 500, True, hands=((-.20, .14), (-.24, .16)), lean=.34, mood='tired', look=(.8, 0), feet=walk(t, .15, .05, 9))
        room(c, t, 'clear', 0, .7, 0, True, True, dark=.52, snowing=0, tbl=False, actors=act)
    vignette(c, .48)
FX = 850      # where the fort stands: well back from the stove
def fortroom(c, t, fire=.75, face=None, up=1.0, inside=None, look=(1130, 640, 1.42), front=None, dark=.52):
    with Look(c, *look):
        def act(c):
            fort(c, FX, 950, 620, t, True); (inside(c) if inside else sit(c, FX, 920, 300, t, **(face or dict(mood='smug', look=(.8, 0))))); c.save(); c.translate(0, -620 * (1 - up)); fort(c, FX, 950, 620, t); c.restore()
        room(c, t, 'clear', 0, fire, 0, True, True, tbl=False, dark=dark, snowing=0, actors=act, front=front, holes=[(FX, 780, 420, .9, .55)])
def s_fortup(c, t, u, d):
    up = out_back((t - A('n6c2', 12) - .3) / .5, 1.1) if t > A('n6c2', 12) + .3 else 0; f3 = A('n6c2', 22) - .1
    def fr(c):
        if t > f3:
            q = ease((t - f3) / .4); y = 880; x0, x1 = 1186, lerp(1186, 1306, q)
            for w, col in ((18, INK), (8, SUN)): line(c, [(x0, y), (x1, y)], w, col); line(c, [(x0, y - 26), (x0, y + 26)], w, col); line(c, [(x1, y - 26), (x1, y + 26)], w, col)
    fortroom(c, t, .8, dict(mood='happy' if up > .9 else 'calm', look=(.8, -.2)), clamp(up, 0, 1.05), look=(1110, 640, lerp(1.55, 1.38, ease(u / d))), front=fr)
    if t > f3: stamp(c, '3 FEET', 1170, 760, 92, t - f3, SUN, -.03)
    fact_tag(c, t, f3, S1('n6c2') + .6, 'US FIRE ADMINISTRATION'); vignette(c, .48)
def flake(c, x, y, r, rot, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for i in range(6): c.save(); c.rotate(i * math.pi / 3); line(c, [(0, 0), (0, -r)], r * .10, (1, 1, 1), a); [line(c, [(0, -r * q), (sg * r * .22, -r * (q + .17))], r * .075, (1, 1, 1), a) for q in (.42, .66) for sg in (-1, 1)]; c.restore()
    c.restore()
def s_insul(c, t, u, d):
    zi = ease(ramp(t, A('n6d', 8) - .2, A('n6d', 8) + .3)) * (1 - ease(ramp(t, A('n6d', 14) - .2, A('n6d', 14) + .2))); back = t > A('n6d', 14) - .1
    with Cam(c, 1.0 + .05 * u / d, CX, 560):
        blit(c, peaks('clear'), -190, -80); cutaway(c, 960, 930, 960, t, (1, .12, .12, .2), 1.05, 1, 'clear', lambda c: hero(c, -60, -6, 230, mood='happy', pack=False, look=(.5, 0)), 1, 0, .1)
        q = ease(ramp(t, A('n6d', 14), A('n6d', 14) + .4))
        for sg in (-1, 1):
            for i in range(3): v = (t * .8 + i / 3) % 1; x = 960 + sg * lerp(250, 420, 1 - abs(2 * v - 1)); y = 720 + i * 74; line(c, [(x - sg * 40, y), (x, y)], 13, SUN, q * .95); poly(c, [(x + sg * 22 * (1 if v < .5 else -1), y), (x - sg * 6 * (1 if v < .5 else -1), y - 20), (x - sg * 6 * (1 if v < .5 else -1), y + 20)]); fillc(c, SUN, q * .95)
        if t > A('n6d', 19) - .1:   # the drift turns into a quilt
            q2 = ease((t - A('n6d', 19) + .1) / .5)
            for sg in (-1, 1):
                c.save(); c.new_path(); c.move_to(960 + sg * 404, 930); c.line_to(960 + sg * 404, 600); c.curve_to(960 + sg * 500, 585, 960 + sg * 590, 660, 960 + sg * 680, 810); c.curve_to(960 + sg * 720, 880, 960 + sg * 760, 920, 960 + sg * 800, 930); c.close_path(); c.clip()
                for i in range(6):
                    for j in range(5): c.rectangle(960 + (sg * 404 if sg > 0 else -804) + i * 70, 580 + j * 72, 70, 72); fillc(c, (('E8354A', 'FFC23D', '3E5FB8', 'F2B8C6', '39A96B')[(i * 2 + j) % 5]), .80 * q2)
                [line(c, [(960 + (sg * 404 if sg > 0 else -804) + i * 70, 560), (960 + (sg * 404 if sg > 0 else -804) + i * 70, 940)], 5, PAPER, .9 * q2) for i in range(7)]; [line(c, [(960 - 820 if sg < 0 else 1360, 580 + j * 72), (960 - 390 if sg < 0 else 1780, 580 + j * 72)], 5, PAPER, .9 * q2) for j in range(6)]; c.restore()
    if zi > .02:
        with Cam(c, max(.02, zi), 1490, 420):
            c.arc(1490, 420, 300, 0, 2 * math.pi); c.save(); c.clip_preserve(); fillc(c, '2C62B8'); R = random.Random(4); [flake(c, 1230 + (i % 5) * 130 + R.uniform(-20, 20), 180 + (i // 5) * 122 + R.uniform(-18, 18), 60, R.uniform(0, 1)) for i in range(25)]
            [(c.arc(1290 + (i * 137) % 420, 230 + (i * 91) % 400, 15 + 5 * math.sin(t * 3 + i), 0, 2 * math.pi), c.set_source_rgba(1, .85, .45, .9), c.set_line_width(5), c.stroke()) for i in range(12)]; c.restore(); c.arc(1490, 420, 300, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(13); c.stroke(); text(c, 'TRAPPED AIR', 1490, 446, 84, SUN, stroke=13)
    fact_tag(c, t, A('n6d', 8), A('n6d', 22), 'NATIONAL SNOW AND ICE DATA CENTER'); vignette(c, .42)
def s_dig(c, t, u, d):
    pipe_ = ease(ramp(t, A('n6d', 27) - .1, A('n6d', 29) + .1)); a = math.sin(t * 6)
    with Look(c, lerp(900, 1060, pipe_), lerp(730, 430, pipe_), 1.42):
        blit(c, peaks('clear'), -190, -80); P = TOP['clear']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((250, 760, 420), (90, 840, 560), (1700, 770, 460), (1850, 880, 640)))]; cabin_out(c, 1000, 850, 900, t, 0, .72, .2, .8, 'clear', 1, .7, 0, slab=1)
        he(c, 640, 880, 300, hands=((.16, .10 + .05 * a), (.26, .06 + .10 * a)), lean=.28 + .06 * a, mood='tired', look=(.8, .3)); line(c, [(640 + 40, 880 - 150), (640 + 170, 880 - 40 + 26 * a)], 16, INK); line(c, [(640 + 40, 880 - 150), (640 + 170, 880 - 40 + 26 * a)], 8, rgb('C98A4B')); rr(c, 640 + 150, 880 - 62 + 26 * a, 66, 50, 10); fill_stroke(c, rgb('8E97C4'), 9); [lump(c, 850 - 190 * v, 800 - 330 * v * (1 - v) - 20, 17 - 6 * v, i + v * 4) for i in range(5) for v in [(t * 1.1 + i / 5) % 1]]
        for x, y, q in ((840, 640, ease(ramp(t, A('n6d', 26), A('n6d', 26) + .3))), (1214, 70 + 60, pipe_)): tick_(c, x, y, 46, q) if q > .05 else None
    fact_tag(c, t, A('n6d', 24), S1('n6d') + .3, 'CPSC'); vignette(c, .45)
def s_drop(c, t, u, d):
    td = A('n6e', 2) - .1; v = max(0, t - td); y = 420 + 1500 * v * v * .5; hit = y > 800
    c.set_source_rgb(*rgb('171238')); c.paint(); glow(c, 1500, 500, 1000, rgb('FF8A3A'), .22 * flick(t)); planks(c, W, 830, H, '4A3150', 960, 8); shk = 4 * math.sin(t * 40)
    line(c, [(560, -40), (690 + shk, 330)], 150, INK); line(c, [(560, -40), (690 + shk, 330)], 108, mix(TEAL, rgb('3E6FD0'), .4)); c.save(); c.translate(720 + shk, 400); rr(c, -92, -96, 150, 62, 26); fill_stroke(c, PAPER, 15); c.arc(0, 0, 74, 0, 2 * math.pi); fill_stroke(c, mix(EMBER, rgb('5A7BD8'), .25), 18); [line(c, [(40, -30 + i * 26), (92 - 6 * i, -26 + i * 30)], 26, INK) or line(c, [(40, -30 + i * 26), (92 - 6 * i, -26 + i * 30)], 12, mix(EMBER, rgb('5A7BD8'), .25)) for i in range(3)]; c.restore()
    if not hit: cup(c, 850 + 90 * v, y + 60, 190, 0, v * 4.2, 'E8354A')
    else:
        w = t - td - math.sqrt(2 * 380 / 1500); [(c.save(), c.translate(940 + math.cos(a) * 420 * min(w, .5) * (1 + .3 * (i % 3)), 860 - 300 * math.sin(a) * min(w, .5) + 620 * min(w, .5) ** 2), c.rotate(i + 6 * min(w, .5)), poly(c, [(-34, -24), (30, -30), (18, 28)]), fill_stroke(c, rgb('E8354A'), 10), c.restore()) for i, a in enumerate((.3, .9, 1.5, 2.1, 2.7))]; stamp(c, 'CRACK', 1330, 560, 150, w, PAPER, .06)
    vignette(c, .6)
def s_umbles(c, t, u, d):
    tk = A('n6e', 10) - .1; mu = A('n6e', 19) - .15; c.set_source_rgb(*rgb('1B1640')); c.paint(); glow(c, 1500, 700, 1000, rgb('FF8A3A'), .20 * flick(t))
    with Cam(c, punch(u) * (1 + .04 * u / d), 760, 560):
        z = .5 + .5 * math.sin(t * 9); bust(c, 760, 440, 215, t, hands=((-.28 + .10 * math.sin(t * 13), 2.15), (.30 + .12 * math.sin(t * 11), 2.15 + .14 * math.sin(t * 17))) if t < tk else ((-1.0, 3.2), (1.0, 3.2)), shiver=1.2, mood='cold' if t < tk else 'woozy', look=(0, .9) if t < tk else (.5, 0), blue=.55, talk=(.4 + .6 * abs(math.sin(t * 7))) if t > tk else 0, tilt=.06 * math.sin(t * 2)); line(c, [(760, 440 + 215 * 1.35), (760, 1080)], 13, INK); line(c, [(760, 440 + 215 * 1.35), (760, 1080)], 5, rgb('C9D0EE')) if t < tk else None
    if t > tk:
        k = out_back((t - tk) / .28, 1.5); c.save(); c.translate(1410, 380); c.scale(max(.02, k), max(.02, k)); bubble(c, 0, 0, 620, 330, (-330, 60)); R = random.Random(3); n = clamp((t - tk - .1) / 1.6)
        for j in range(3): m = 26; pts = [(-240 + i * 480 / m, -76 + j * 76 + 24 * math.sin(i * 1.9 + j * 2) * R.uniform(.5, 1.2)) for i in range(m + 1)]; pts = pts[:max(2, int(len(pts) * clamp(n * 3 - j)))]; line(c, pts, 12, PENCIL) if n * 3 > j else None
        c.restore(); (stamp(c, 'MUSH', 1410, 660, 120, t - mu, rgb('9CD2FF'), .05) if t > mu else None)
    frost(c, -40, -40, W + 80, H + 80, .55, 8); fact_tag(c, t, S0('n6e') + .4, S1('n6f'), 'CDC'); vignette(c, .5, (.02, .06, .20))
def s_throat(c, t, u, d):
    k = u / d; c.set_source_rgb(*rgb('0E1D52')); c.paint(); glow(c, CX, 500, 1000, rgb('6FA8FF'), .35 + .1 * math.sin(t * 5))
    with Cam(c, 1.15 + .12 * ease(k), CX, 520): bust(c, CX, 500, 270, t, hands=((-3, 6), (3, 6)), front=(False, False), shiver=1.5, mood='cold', look=(.8 * math.sin(t * 1.6), 0), blue=.85); breath(c, CX + 60, 660, 260, t, 1.4, .5)
    frost(c, -40, -40, W + 80, H + 80, .75 + .25 * k, 8); vignette(c, .6, (.02, .08, .28))
def s_layers(c, t, u, d):
    a, b = A('n6g', 2) - .06, A('n6g', 6) - .06
    if t < a:
        with Look(c, 990, 640, 1.9): bg = room(c, t, 'clear', 0, .7, 0, True, True, tbl=False, dark=.36, snowing=0, actors=lambda c: (bust(c, 990, 560, 110, t, hands=((-1.5, 1.2), (1.5, 1.2)), shiver=.8, mood='cold', look=(0, .2), blue=.3), [(c.new_path(), c.move_to(990 + s * 30, 690), c.curve_to(990 + s * 170, 690, 990 + s * 190, 820, 990 + s * 180, 1000), c.line_to(990 + s * 24, 1000), c.close_path(), fill_stroke(c, rgb('E8354A'), 13)) for s in (-1, 1)]))
    elif t < b:
        c.set_source_rgb(*rgb('2A1B3E')); c.paint(); glow(c, CX, 560, 1000, EMBER, .45 * flick(t)); rr(c, -60, 830, 2100, 400, 20); fill_stroke(c, rgb('4C8BE8'), 18); v = t - a
        with Cam(c, punch(v), CX, 560): cup(c, CX - 20, 842, 520, 0, 0, 'E8354A', 1, t); oval(c, CX - 10, 330, 236, 34); fill_stroke(c, rgb('7A4A34'), 15); [(rr(c, CX - 120 + i * 84, 296 + 9 * math.sin(t * 4 + i * 2), 66, 44, 14), fill_stroke(c, PAPER, 9)) for i in range(3)]
        text(c, 'HOT + SWEET', 1580, 420, 92, SUN, stroke=14)
    else:
        with Look(c, 1330, 640, 1.42): room(c, t, 'clear', 0, .8, 0, True, True, tbl=False, dark=.36, snowing=0, actors=lambda c: he(c, 1010, 960 - 14 * abs(math.sin(t * 9)), 520, mood='smug', look=(.7, 0), feet=((-.06, -.13 * max(0, math.sin(t * 9))), (.08, -.13 * max(0, -math.sin(t * 9)))), hands=((-.16, .02 + .12 * math.sin(t * 9)), (.18, .02 - .12 * math.sin(t * 9)))))
    fact_tag(c, t, S0('n6g'), S1('n6g'), 'NATIONAL PARK SERVICE'); vignette(c, .46)
def s_dance(c, t, u, d):
    bt = t * 2 * math.pi * 2.0; m = int((t - S0('n6g')) * 1.0) % 3; x = 1130 + 90 * math.sin(bt / 8); j = 22 * abs(math.sin(bt / 2)); s = math.sin(bt / 2); left = math.sin(bt / 8) < 0
    H_ = (((-.24, -.10 - .10 * s), (.24, -.10 + .10 * s)), ((-.25, .10), (.10 + .16 * s, -.22)), ((-.20 + .12 * s, .02), (.20 + .12 * s, .02)))[m]
    with Look(c, 1290, 620, 1.22 + .04 * abs(s), rot=.012 * s):
        room(c, t, 'clear', 0, .85, 0, True, True, tbl=False, dark=.30, snowing=0, actors=lambda c: he(c, x, 960 - j, 540, left, mood=('happy', 'smug', 'happy')[m], look=(.3 * s, 0), tilt=.16 * s, lean=.14 * s, hands=H_, feet=((-.12 - .03 * s, -.10 * max(0, s)), (.12 + .03 * s, -.10 * max(0, -s)))))
        for i in range(5): v = (t * .5 + i / 5) % 1; text(c, '♪', 0, 0, 1) if 0 else None; q = 14; nx, ny = x + (-1) ** i * (190 + 60 * i % 90), 620 - 200 * v; c.save(); c.translate(nx, ny); c.rotate(.2 * math.sin(t * 4 + i)); oval(c, 0, 0, 17, 13, -.3); fillc(c, SUN, 1 - v); line(c, [(15, -4), (15, -62), (38, -50)], 7, SUN, 1 - v); c.restore()
    if t > A('n6g', 12) - .05: stamp(c, 'BADLY', 470, 330, 140, t - A('n6g', 12), EMBER, -.08)
    if t > A('n6g', 13) - .05: stamp(c, '1 HOUR', 1440, 330, 130, t - A('n6g', 13), SUN, .06)
    vignette(c, .42)
def s_dawn6(c, t, u, d):
    k = ease(ramp(u, .1, 1.6)); s6 = A('n6h', 6) - .1
    with Look(c, 1080, 560, 1.05 + .05 * u / d):
        blit(c, peaks('clear'), -190, -80); blit(c, peaks('dawn'), -190, -80, k); sy = lerp(760, 470, k); glow(c, 700, sy, 760, SUN, .85 * k); c.save(); c.rectangle(-200, -200, 2500, 200 + 612); c.clip(); c.arc(700, sy + 40, 96, 0, 2 * math.pi); fillc(c, 'FFF1C4', k); c.restore()
        P = TOP['dawn' if k > .5 else 'clear']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((90, 840, 560), (1850, 880, 640)))]; cabin_out(c, 1290, 850, 860, t, 0, .74, .2, .5, 'dawn' if k > .5 else 'clear', 1, .5, slab=1)
    if t > s6: stamp(c, '6', 400, 360, 330, t - s6, SUN, -.04)
    vignette(c, .35)

# ---------------- night seven ----------------
def s_slat(c, t, u, d):
    k = ease(ramp(t, A('n7a', 8) - .25, A('n7a', 9) + .1)); f = ease(ramp(t, A('n7a', 9) + .1, A('n7a', 11)))
    with Look(c, 1400, 640, 2.0 + .1 * u / d): room(c, t, 'clear', 0, .25 + .6 * f, 0, True, True, tbl=False, dark=.58, snowing=0, sdoor=1, logs=0, actors=lambda c: (he(c, 1090, 960, 500, mood='tired', look=(.8, .2), hands=((.18, .02), (.30, .03)), lean=.16, crouch=.15), plank(c, lerp(1250, 1405, k), lerp(716, 676, k), lerp(270, 150, k), 26, -.10)))
    vignette(c, .55)
def s_pb(c, t, u, d):
    a, b = A('n7a', 14) - .1, A('n7a', 17) - .1; c.set_source_rgb(*rgb('241A3C')); c.paint(); glow(c, 960, 460, 1000, SUN, .25 * flick(t)); rr(c, -60, 800, 2100, 500, 20); fill_stroke(c, rgb('6B3C33'), 18)
    with Cam(c, 1.0 + .05 * u / d, CX, 560):
        oval(c, 960, 812, 420, 60); fill_stroke(c, PAPER, 16); oval(c, 960, 806, 300, 36); c.set_source_rgba(*INK, .25); c.set_line_width(6); c.stroke()
        # a sandwich where everything is peanut butter
        for t0, y, h_, w, col in ((a, 786, 62, 190, 'B9783C'), (a + .22, 728, 34, 206, 'E3B071'), (b, 694, 62, 186, 'B9783C')):
            if t > t0:
                k = min(1, (t - t0) / .15); yy = lerp(200, y, k * k); q = 1 + .10 * max(0, 1 - (t - t0 - .15) * 5) * (t > t0 + .15); c.save(); c.translate(960, yy); c.scale(q, 2 - q)
                if h_ > 40: rr(c, -w, -h_, 2 * w, h_, 24); fill_stroke(c, rgb(col), 14); rr(c, -w + 24, -h_ + 14, 2 * w - 120, 12, 6); c.set_source_rgba(1, 1, 1, .35); c.fill()
                else: c.new_path(); c.move_to(-w, -h_); c.line_to(w, -h_); [c.curve_to(w - m * w / 4 + 6, 14, w - m * w / 4 - w / 4 - 6, 14 + 12 * (m % 3), w - (m + 1) * w / 4, -6) for m in range(8)]; c.close_path(); fill_stroke(c, rgb(col), 13)
                c.restore()
        if t > S1('n7a') - .05: line(c, [(960, 636), (960, 490)], 12, INK); line(c, [(960, 636), (960, 490)], 5, rgb('E9D3B4')); poly(c, [(960, 490), (1056, 520), (960, 550)]); fill_stroke(c, EMBER, 9)
    head(c, 330, 720, 200, mood='tired', look=(.9, .3), halo=False); vignette(c, .5)
def s_look7(c, t, u, d):
    th = A('n7b', 3); p = ease(ramp(u, .1, th - S0('n7b') + .2)); z = ease(ramp(t, A('n7b', 5) - .2, A('n7b', 7) + .5))
    with Look(c, lerp(lerp(560, 1800, p), 1960, z), lerp(600, 410, z), lerp(1.30, 2.3, z)):
        room(c, t, 'clear', 0, .30, 0, True, True, tbl=False, coats=3, dark=.70, snowing=0, holes=[(1982, 380, 230, .7, z)]); glow(c, 1982, 380, 220, SUN, .55 * z)
        R = random.Random(8); [line(c, [(x, 860 + R.uniform(0, 60)), (x + R.uniform(20, 60), 866 + R.uniform(0, 60))], 6, rgb('EBC088'), .7) for x in (700, 830, 1000, 1180, 1660, 1770)]
    vignette(c, .6)
def p_burn(c, t): c.rectangle(-420, -300, 840, 620); fillc(c, '2A1630'); glow(c, 0, 200, 520, EMBER, .8 * flick(t)); [flame(c, -250 + i * 125, 260, 300 + 50 * math.sin(t * 5 + i), t + i * .3, 1, i) for i in range(5)]; book(c, 0, -10, 300, .12 + .02 * math.sin(t * 9)); [flame(c, -70 + i * 70, 150, 130, t + i, .95, i + 5) for i in range(3)]
def p_keep(c, t): c.save(); c.translate(-420, 0); logwall(c, 860, -300, 320, 78, seed=6); c.restore(); rr(c, -430, 150, 860, 44, 6); fill_stroke(c, rgb('5E382E'), 13); book(c, -30, 0, 290, -.04); radio(c, 250, 150, 210, 0); c.save(); c.translate(-250, 150); lantern(c, 0, -56, 130); c.restore(); glow(c, -250, 90, 260, SUN, .5 * flick(t)); c.rectangle(-420, -300, 840, 620); fillc(c, INK, .18)
def s_q7(c, t, u, d):
    """A question nobody can answer for him: the timer runs out and nothing happens."""
    tm = S1('q7') + .10; te = S0('n7c') - .35; f = ease(ramp(t, te - .05, te + .30)); vgrad(c, [(0, '1A1030'), (1, '2E1A30')]); glow(c, CX, 1000, 900, EMBER, .35 * flick(t)); c.push_group() if f > 0 else None
    duel(c, t, S0('q7') - .05, A('q7', 4) - .1, tm, te, None, (p_burn, p_keep), ('BURN IT', 'KEEP IT'))
    if f > 0: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - f)
    if t >= te: k = out_back((t - te) / .25, 1.5); c.arc(CX, 486, 76, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); text(c, '?', CX, 520, 96 * min(1.1, k), SUN)
    vignette(c, .5)
def s_hold(c, t, u, d):
    c.set_source_rgb(*rgb('1C0F24')); c.paint(); glow(c, 1400, 760, 1200, EMBER, .75 * flick(t)); k = ease(u / d)
    with Cam(c, 1.0 + .06 * k, CX, 560):
        [flame(c, 1080 + i * 150, 1120, 560 + 80 * math.sin(t * 5 + i * 1.7), t + i * .33, 1, i) for i in range(6)]; x, y = lerp(700, 880, k), 470 + 6 * math.sin(t * 6)
        line(c, [(-60, 900), (x - 160, y + 90)], 150, INK); line(c, [(-60, 900), (x - 160, y + 90)], 108, TEAL); book(c, x, y, 420, -.10 + .03 * math.sin(t * 3)); c.arc(x - 146, y + 90, 78, 0, 2 * math.pi); fill_stroke(c, EMBER, 19); rr(c, x - 160, y + 20, 110, 52, 26); fill_stroke(c, EMBER, 16)
    for i in range(14): v = (t * .5 + i / 14) % 1; puff(c, 950 + (i * 131) % 900 + 30 * math.sin(t * 2 + i), 900 - 800 * v, 5 + i % 4, mix(EMBER, SUN, (i % 5) / 5), 1 - v)
    vignette(c, .55)
def s_R(c, t, u, d):
    """R, years ago, on the same rug by the same stove."""
    jk = A('n7c', 15) - .2; les = A('n7c', 25) - .2
    with Look(c, lerp(1270, 1310, u / d), 625, 1.25 + .08 * ease(u / d)):
        def act(c):
            x, y, s = 1130, 965, 360; r = s * .24; hy = y - s * .82; c.new_path(); c.move_to(x - s * .23, y - 8); c.curve_to(x - s * .30, y - s * .22, x - s * .27, hy + r * 1.3, x, hy + r * 1.0); c.curve_to(x + s * .27, hy + r * 1.3, x + s * .30, y - s * .22, x + s * .23, y - 8); c.close_path(); fill_stroke(c, rgb('C2284B'), 11)
            for k in (1, -1): a, b, q = (x + k * s * .10, y - s * .08), (x + k * s * .43, y - s * .10), (x - k * s * .10, y - s * .015); line(c, [a, b, q], s * .145, INK); line(c, [a, b, q], s * .10, rgb('3A4F7A'))
            c.save(); c.translate(x + 6, y - 96); c.scale(1, .6); rr(c, -92, -56, 184, 112, 10); fill_stroke(c, rgb('2F7F78'), 9); [(rr(c, kk * 44 - 41, -48, 82, 96, 7), fill_stroke(c, PAPER, 6)) for kk in (-1, 1)]; c.restore(); w = 9 * math.sin(t * 11)
            line(c, [(x - s * .23, hy + r * 1.8), (x - s * .36, y - s * .32), (x - 60, y - 92)], 44, INK); line(c, [(x - s * .23, hy + r * 1.8), (x - s * .36, y - s * .32), (x - 60, y - 92)], 30, rgb('C2284B')); hx = x + 46 + w; line(c, [(x + s * .23, hy + r * 1.8), (x + s * .36, y - s * .32), (hx, y - 108)], 44, INK); line(c, [(x + s * .23, hy + r * 1.8), (x + s * .36, y - s * .32), (hx, y - 108)], 30, rgb('C2284B')); [(c.arc(a, b, 15, 0, 2 * math.pi), fill_stroke(c, SKIN, 8)) for a, b in ((x - 58, y - 90), (hx, y - 108))]; pencil(c, hx - 8, y - 92, .26, -1.0); ruth_head(c, x, hy, r, mood='grin' if t > jk else 'soft', look=(.2, .8), hat=False, young=True)
        room(c, t, 'storm', 0, .95, 3, True, True, bk=False, dark=.40, actors=act)
    c.set_source_rgba(1, .72, .36, .13); c.paint()
    for i, (s, x, y, r) in enumerate((('I can do the math', 1300, 250, -.05), ('I am a genius', 1480, 400, .05), ("I'm not answering", 1330, 540, -.04))):
        a0 = jk + i * .75; v = (t - a0) / 2.6
        if 0 < v < 1: c.push_group(); note(c, s, x, y - 40 * v, 74, r, PAPER); c.pop_group_to_source(); c.paint_with_alpha(min(1, v * 6, (1 - v) * 4))
    vignette(c, .60, (.10, .05, .02))
def s_back(c, t, u, d):
    k = ease(ramp(u, .05, .55))
    with Look(c, 1930, 420, 1.9): room(c, t, 'clear', 0, .4, 0, True, True, bk=False, tbl=False, dark=.38, snowing=0, holes=[(1982, 380, 300, .8, .7)], actors=lambda c: (book(c, lerp(1830, 1982, k), lerp(470, 372, k), 108 + 30 * (1 - k), -.12 * (1 - k)), line(c, [(1600, 960), (lerp(1770, 1922, k), lerp(500, 400, k))], 84, INK), line(c, [(1600, 960), (lerp(1770, 1922, k), lerp(500, 400, k))], 60, TEAL), c.arc(lerp(1772, 1930, k), lerp(492, 392, k), 33, 0, 2 * math.pi), fill_stroke(c, EMBER, 11)))
    vignette(c, .5)
def s_coats(c, t, u, d):
    ks = [A('n7d', 6) - .05 + i * .42 for i in range(4)]; n = sum(t > a for a in ks); b = max(0, 1 - (t - ks[n - 1]) * 5) if n else 0
    with Look(c, 760, 640, 1.42 + .05 * u / d):
        def act(c):
            if n < 4:
                he(c, 800, 955, 540, mood='calm', look=(-.6, 0)) if n == 0 else None
                if n: c.save(); c.translate(800, 960); c.scale(1 + .06 * b, 1 - .05 * b); [(oval(c, 0, -540 * dy, 540 * w, 540 * h_), fill_stroke(c, rgb(col), 13)) for dy, w, h_, col in ((.20, .38, .18, '4C8BE8'), (.32, .425, .17, 'F0A53A'), (.44, .40, .16, '39A96B'))[:n]]; [(rr(c, k * 92 - 48, -38, 97, 46, 19), fill_stroke(c, EMBER, 12)) for k in (-1, 1)]; head(c, 0, -540 * .74, 108, mood='smug', halo=False, look=(0, 0)); c.restore()
            else: c.save(); c.translate(800, 960); c.scale(1 + .06 * b, 1 - .05 * b); coatball(c, 0, 0, 540, t, mood='tired' if t < ks[3] + .5 else 'smug', look=(0, .1)); c.restore()
        room(c, t, 'clear', 0, .4, 0, True, True, tbl=False, coats=max(0, 3 - n), dark=.34, snowing=0, holes=[(800, 700, 420, .8, .6)], actors=act)
    vignette(c, .45)
def s_wait7(c, t, u, d):
    """He waits in the dark, and the sun comes in through the window."""
    t0 = A('n7e', 8) - .25; k = ease(ramp(t, t0, t0 + 1.6)); sv = T7_
    with Look(c, 960, lerp(556, 580, u / d), 1.36 + .19 * ease(u / d)):
        def fr(c):
            c.save(); c.set_operator(cairo.OPERATOR_OVER); poly(c, [(812, 268), (1112, 268), (1520, 1080), (560, 1080)]); grad(c, 0, 268, 0, 1080, ((0, (1, .86, .52), .62 * k), (1, (1, .72, .38), .05 * k))); c.fill(); [(c.arc(760 + (i * 97) % 560, 360 + ((i * 131 + t * 26) % 620), 3 + i % 3, 0, 2 * math.pi), fillc(c, SUN_L, .8 * k)) for i in range(22)]; c.restore()
        room(c, t, 'clear' if k < .45 else 'dawn', 0, lerp(.15, .05, k), 0, False, True, tbl=False, coats=0, dark=lerp(.60, .04, k), snowing=0, ember=.3 * (1 - k), actors=lambda c: (chair(c, 760, 960, 300), coatball(c, 960, 965, 430, t, mood='tired' if t < sv + .3 else 'happy', look=(.1, -.7), blink=1 if (t * .5) % 1 < .05 and k < .3 else 0)), front=fr if k > .01 else None)
    glow(c, 960, 380, 900, SUN, .30 * k); (stamp(c, '7', 1560, 420, 360, t - sv, SUN, .05) if t > sv else None); vignette(c, lerp(.55, .35, k))
T7_ = A('n7e', 13) - .06
def roadside(c, t, tod='sun', fire=0, who=None, foxy=False, slide=1, town=0):
    """The pass by day, with the heap across the road."""
    pass_view(c, t, tod, slide, town, True, 0, fire, .8); who(c) if who else None
def s_nobody(c, t, u, d):
    with Look(c, lerp(1290, 1180, ease(u / d)), 700, lerp(1.5, 1.0, ease(u / d))): roadside(c, t, 'dawn', 0, lambda c: coatball(c, 1770, 812, 92, t, mood='calm', look=(-.9, 0)))
    vignette(c, .32)

# ---------------- the morning ----------------
def s_eight(c, t, u, d):
    n9 = A('n8a', 3) - .10; w = t > n9
    with Look(c, 820, 740, 1.55 + .04 * u / d):
        blit(c, peaks('sun'), -190, -80); P = TOP['sun']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((250, 760, 420), (90, 840, 560), (1700, 770, 460)))]; cabin_out(c, 1000, 850, 900, t, 0, .70, .2, 0, 'sun', .7, 0, .6, slab=1); coatball(c, 640, 935, 270, t, mood='tired' if w else 'calm', look=(-.9, 0)); (fox(c, 470, 945, 190, t, look=(-1, 0), sad=.6, tail=.6) if w else None)
    c.rectangle(0, 0, W, H); fillc(c, (.08, .10, .25), .55 * max(0, 1 - abs(t - n9) * 9)); vignette(c, .28)
def plume(c, x, y, s, t, k=1.0, dir_=-1):
    R = random.Random(5); P_ = []
    for i in range(110): v = (t * .55 + i / 110) % 1; a = R.uniform(-.17, .17); P_.append((x + dir_ * s * .95 * v * (1 + a) + 10 * math.sin(i), y - s * (2.0 * v * (1 + a * .5) - 1.75 * v * v), s * (.022 + .11 * v) * R.uniform(.6, 1.25), .95 * (1 - v ** 2.4)))
    plume_(c, P_, k)
def s_upsnow(c, t, u, d):
    k = ease(ramp(t, A('n8b', 3) + .1, A('n8b', 6)))
    with Look(c, lerp(980, 940, u / d), lerp(600, 560, u / d), 1.12 + .05 * u / d):
        blit(c, peaks('sun'), -190, -80); plume(c, 1010, 730, 960 * (.35 + .65 * k), t, k) if k > .02 else None; P = TOP['sun']
        for i in range(13): snow_pine(c, 40 + i * 160 + 30 * (i % 2), 800 + 22 * (i % 3), 330 + 60 * (i % 3), P, i)
        for i in range(5): snow_pine(c, 120 + i * 470, 1130, 620, P, 40 + i)
    vignette(c, .3)
def s_break(c, t, u, d):
    k = u / d; x = lerp(60, 1010, ease(clamp(k * 1.15))); op = ease(ramp(k, .10, .75)); sh = 12 * (1 - k)
    with Look(c, CX, 540, 1.06, dx=sh * noise(t * 13), dy=sh * noise(t * 12, 2)):
        blit(c, peaks('sun'), -190, -80); P = TOP['sun']; [snow_pine(c, xx, y, s, P, i) for i, (xx, y, s) in enumerate(((1700, 790, 460), (1500, 740, 300), (180, 760, 380)))]; blower(c, x - 130, 940, 1050, t, 1.0, 1, 1.4)
        c.new_path(); x0 = lerp(560, 1500, op); c.move_to(x0, 1100); c.line_to(x0 + 40, 800); c.curve_to(x0 + 90, 640, x0 + 240, 560, x0 + 420, 600); c.curve_to(x0 + 700, 640, 2200, 700, 2400, 760); c.line_to(2400, 1200); c.line_to(x0, 1200); c.close_path(); grad(c, 0, 600, 0, 1100, ((0, 'FFFFFF'), (1, 'B7CDEF'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); R = random.Random(3); [lump(c, x0 + 60 + R.uniform(0, 700), 720 + R.uniform(0, 330), R.uniform(20, 56), i) for i in range(26)]
        for i in range(26): a = R.uniform(-1.9, .3); v = (t * 1.6 + i / 26) % 1; lump(c, x0 + 20 + math.cos(a) * 420 * v, 800 + math.sin(a) * 420 * v + 420 * v * v, R.uniform(10, 34) * (1 - .5 * v), i + v * 5) if k < .95 else None
        c.rectangle(-100, 990, x0 + 60, 200); fillc(c, 'D9E6FA', .0)
    vignette(c, .28)
def yard(c, t, empty=False):
    """The clearing in the sun, the blower parked on the left, the cabin on the right."""
    blit(c, peaks('sun'), -190, -80); P = TOP['sun']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((1850, 870, 620), (1130, 730, 260), (980, 740, 220)))]; cabin_out(c, 1500, 860, 760, t, 0, .62, .2, 0, 'sun', .5, 0, .8, slab=1)
def s_climb(c, t, u, d):
    k = ease(ramp(u, .1, .9))
    with Look(c, 760, 620, 1.36): yard(c, t); blower(c, 470, 930, 980, t * .0 + 2, 0, .4, 0, driver=False); person(c, lerp(470, 660, k), lerp(740, 950, k * k), 420, lambda c, x, y, r: ruth_head(c, x, y, r, mood='calm', look=(.8, 0)), 'FF7A2E', stripe='E9F26A', feet=walk(t, .10, .04, 8) if k > .3 else ((-.10, -.05), (.08, 0)), hands=((-.18, -.02), (.18, .05)), lean=.05)
    vignette(c, .28)
def s_looks(c, t, u, d):
    e = A('n8c', 8) - .1; k = ease((t - e) / .4)
    if t < e:
        with Look(c, 1010, 640, 1.30): yard(c, t); blower(c, 380, 930, 980, 2, 0, .4, 0, driver=False); person(c, 830, 940, 420, lambda c, x, y, r: ruth_head(c, x, y, r, mood='calm', look=(.8, -.1)), 'FF7A2E', stripe='E9F26A'); coatball(c, 1190, 950, 350, t, mood='happy', look=(-.8, .1))
    else:
        with Look(c, lerp(660, 545, k), 640, lerp(1.4, 1.85, k)): room(c, t, 'sun', 0, 0, 0, False, True, tbl=False, coats=0, dark=.02, snowing=0, actors=lambda c: (person(c, 860, 960, 460, lambda c, x, y, r: (c.save(), c.translate(x, 0), c.scale(-1, 1), c.translate(-x, 0), ruth_head(c, x, y, r, mood='soft', look=(.9, .5)), c.restore()), 'FF7A2E', stripe='E9F26A', facing=-1), rr(c, 446, 590, 216, 170, 16), c.set_source_rgba(*SUN, .9 * abs(math.sin(t * 3))), c.set_line_width(8), c.set_dash([20, 14]), c.stroke(), c.set_dash([])))
    vignette(c, .3)
def ruthshot(c, t, u, d, key, mood='soft', look=(.7, 0), x=760, z=1.0, bgx=0, left=None, right=None, extra=None):
    with Look(c, CX + bgx, 540, 1.02 + .05 * u / d): yard(c, t); blower(c, 330, 930, 900, 2, 0, .3, 0, driver=False)
    c.set_source_rgba(.10, .20, .45, .16); c.paint()
    with Cam(c, punch(u, .03) * z, x, 540): ruth(c, x, 430, 205, t, left, right, mood=mood, look=look, talk=talk_amt(L[key], t) * .9, blink=1 if (t * .37) % 1 < .035 else 0)
    if extra: extra(c)
    vignette(c, .3)
def s_wood(c, t, u, d): ruthshot(c, t, u, d, 'r8a', 'soft', (.8, .05), 900)
def s_voice(c, t, u, d):
    k = A('n8d', 4) - .15; vgrad(c, [(0, '3E86D8'), (1, 'BFE0FA')])
    for i, (s, x, y, r) in enumerate((('I can do the math', 90, 240, -.05), ('Free freezer.', 1430, 240, .05), ('I am a genius', 1400, 430, -.04), ('Something ate my sausages', 40, 420, .04), ("I'm not answering", 1420, 640, .05), ('Could not get warm', 60, 640, -.03))):
        a0 = k + i * .16
        if t > a0: v = t - a0; c.push_group(); note(c, s, x, y - 12 * v, 66, r, PENCIL); c.pop_group_to_source(); c.paint_with_alpha(min(1, v * 5) * .95)
    with Cam(c, 1.0 + .10 * ease(u / d), CX, 560): coatball(c, CX, 1230, 1050, t, mood='calm' if t < A('n8d', 2) else 'shock', look=(-.3 if t < k else .2 * math.sin(t * 5), .05))
    vignette(c, .35)
def s_sister(c, t, u, d):
    def ph(c):
        k = out_back((u - .1) / .3, 1.4)
        def scr(c): text(c, '10:12', -190, -452, 46, INK); n = int(clamp((u - .3) / 1.7) * 163); text(c, 'MISSED CALLS', 0, -300, 62, rgb('6A72A8')); text(c, str(n), 0, -80, 220, rgb('F0283C')); rr(c, -236, 20, 472, 150, 40); fillc(c, 'E4E9FF'); text(c, 'CABIN SISTER', 0, 114, 64, INK); [(rr(c, -236, 200 + i * 96, 472, 78, 26), fillc(c, 'EEF1FF'), text(c, f'{9 - i}:00 AM', 0, 256 + i * 96, 48, rgb('8E97C4'))) for i in range(3)]
        phone(c, 1390, lerp(1500, 500, min(1.05, k)), .72, .06 + .01 * math.sin(t * 9), scr); c.arc(1200, lerp(1700, 700, min(1.05, k)), 60, 0, 2 * math.pi); fill_stroke(c, WORK, 18)
    ruthshot(c, t, u, d, 'r8a2', 'grin' if t > A('r8a2', 7) else 'soft', (.5, .1), 640, extra=ph)
def cleared(c, x):
    """The channel the machine has cut through the heap, from the valley side up to x."""
    y = lambda q, off: 836 + off - (q - 560) * .045
    c.new_path(); c.move_to(540, 896); c.line_to(x, y(x, 40)); c.line_to(x + 26, y(x, -46)); c.line_to(600, 812); c.close_path(); fillc(c, 'EEF4FD'); c.new_path(); c.move_to(590, 814); c.line_to(x + 26, y(x, -46)); c.line_to(x + 22, y(x, -18)); c.line_to(580, 842); c.close_path(); fillc(c, 'A9C6EE')
    line(c, [(545, 894), (x, y(x, 40))], 7, rgb('9DBEEA')); [line(c, [(620 + i * 92, y(620 + i * 92, 14)), (670 + i * 92, y(670 + i * 92, 13))], 5, rgb('C6DAF5')) for i in range(11) if 670 + i * 92 < x]
def s_one(c, t, u, d):
    k = ease(ramp(t, A('n8d2', 6) - .2, A('n8d2', 10) + .2))
    with Look(c, 1250, 740, 1.12 + .04 * u / d):
        roadside(c, t, 'sun', 0, None, slide=1); x = lerp(640, 1500, k)
        cleared(c, x)
        c.save(); c.translate(x + 10, 872 - (x - 560) * .045); c.rotate(-.045); blower(c, 0, 0, 250, t, 1, .5, 1.2); c.restore()
        a = out_back((t - A('n8d2', 1)) / .3, 1.6)
        if t > A('n8d2', 1): px, py = 1960, 520; c.save(); c.translate(px, py); c.scale(a, a); c.new_path(); c.move_to(0, 0); c.curve_to(-34, -60, -74, -90, -74, -142); c.arc(0, -142, 74, math.pi, 2 * math.pi); c.curve_to(74, -90, 34, -60, 0, 0); c.close_path(); fill_stroke(c, rgb('F0283C'), 13); head(c, 0, -142, 46, sun=1, halo=False, lw=6, mood='happy'); c.restore()
    fact_tag(c, t, S0('n8d2') + .3, S1('n8d2') + .4, 'TELL SOMEONE WHERE YOU ARE GOING'); vignette(c, .3)
def s_hand(c, t, u, d):
    k = ease(ramp(u, .1, 1.0)); c.set_source_rgb(*rgb('7FB6EE')); c.paint(); blit(c, peaks('sun', 900), -190, -340); f = clamp((t - A('n8e', 6)) / .9)
    if t < A('n8e', 5) - .05:
        with Cam(c, 1.02 + .05 * u, CX, 540):
            x = lerp(620, 960, k); line(c, [(-60, 1000), (x - 220, 640)], 170, INK); line(c, [(-60, 1000), (x - 220, 640)], 124, rgb('E8354A')); line(c, [(2000, 1040), (lerp(1700, 1240, k), 640)], 190, INK); line(c, [(2000, 1040), (lerp(1700, 1240, k), 640)], 142, rgb('FF7A2E')); book(c, x, 500, 460, .04); c.arc(x - 196, 610, 84, 0, 2 * math.pi); fill_stroke(c, EMBER, 20); glove(c, lerp(1640, 1190, k), 610, 175, -1.45, 0, -1, False)
        vignette(c, .3)
    else: spread(c, t, nightpage(4, 1), lambda c: (text(c, 'NIGHT 5', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True), page5(c)) if f > .5 else nightpage(3)(c), z=1.02, light=.25, bg=('6FA6DC', '3E6FB0'), hands=False, flip=f if 0 < f < 1 else None); vignette(c, .35)
def s_glove(c, t, u, d):
    fl = A('n8e', 22) - .2; z = ease(ramp(t, A('n8e', 17) - .3, fl + .5))
    with Look(c, lerp(CX, 1250, z), lerp(540, 560, z), lerp(1.0, 1.55, z)):
        spread(c, t, nightpage(4, 1), lambda c: (text(c, 'NIGHT 5', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True), page5(c)), light=.25, bg=('6FA6DC', '3E6FB0'), hands=False); w = 1 if t < fl else 1; p = max(0, 1 - abs(t - A('n8e', 23) - .2) * 3); glove(c, 1290, 690 + 6 * math.sin(t * 1.5), 250, -.16 + .02 * math.sin(t * 1.3), 1, 1, True)
        for i, (x, y) in enumerate(((1420, 470), (1510, 520))):
            if t > fl + .3 * i: k = out_back((t - fl - .3 * i) / .3, 1.8); c.new_path(); c.arc(x, y, 58 * k, 0, 2 * math.pi); c.set_source_rgba(*rgb('F0283C'), .9); c.set_line_width(9); c.set_dash([18, 12]); c.stroke(); c.set_dash([])
    vignette(c, .42)
def s_mile(c, t, u, d):
    """Night five, years ago."""
    k = u / d; m = A('r8b', 6) - .2
    with Look(c, lerp(1300, 1040, k), 760, 1.5):
        pass_view(c, t, 'clear', 0, 1, True, 0, 0); x = lerp(1560, 1010, k); y = 846 - (x - 700) * .044; person(c, x, y, 130, lambda c, a, b, r: (c.save(), c.translate(a, 0), c.scale(-1, 1), c.translate(-a, 0), ruth_head(c, a, b, r, mood='sad', look=(.8, 0), hat=False, young=True), c.restore()), 'C2284B', '3A4F7A', 'D79A72', feet=walk(t, .13, .05, 6), facing=-1, lean=-.10, hands=((-.16, .16), (-.10, .18)))
        flakes(c, t, .9 * ease(ramp(t, m, m + 1.2)), 1.6)
    c.set_source_rgba(.85, .92, 1, .34 * ease(ramp(t, m, S1('r8b') + .5))); c.paint(); vignette(c, .62, (.02, .04, .14))
def s_lefthand(c, t, u, d):
    """Writing with the wrong hand."""
    n = clamp((t - A('r8c', 1) - .1) / 2.2); vgrad(c, [(0, '6A4B7A'), (1, '3A2A52')]); glow(c, 600, 200, 1000, SUN_L, .35); s = 'DON'
    with Cam(c, 1.0 + .05 * u / d, CX, 540):
        c.save(); c.translate(980, 540); c.rotate(-.05); rr(c, -640, -380, 1280, 900, 16); fill_stroke(c, PAPER, 14); [line(c, [(-600, -240 + j * 130), (600, -240 + j * 130)], 4, rgb('9DB4DC'), .5) for j in range(6)]; R = random.Random(3); xx = -480; tipx, tipy = -480, 40
        c.select_font_face('Patrick Hand'); 
        for i, ch in enumerate("DON'T"):
            k = 360 * R.uniform(.86, 1.22); rot = R.uniform(-.20, .20); dy = R.uniform(-36, 36); c.set_font_size(k); w = c.text_extents(ch)[4]; v = clamp(n * 5 - i)
            if v > 0: c.save(); c.translate(xx + w / 2, 60 + dy); c.rotate(rot); c.rectangle(-w, -k, w * 2 * v + w * .0 + 1, k * 1.6) if v < 1 else c.rectangle(-w * 2, -k * 1.4, w * 4, k * 2.4); c.clip(); c.new_path(); c.move_to(-w / 2, 0); c.text_path(ch); c.set_source_rgb(*PENCIL); c.set_line_width(24); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill(); c.restore(); tipx, tipy = xx + w * v, 60 + dy - 60 * abs(math.sin(v * 9))
            xx += w * 1.08 + {'N': 14, "'": 62}.get(ch, 0)
        jx, jy = tipx + 7 * math.sin(t * 31), tipy + 7 * math.sin(t * 27); pencil(c, jx, jy, 1.55, 2.55); hx, hy = jx - 190, jy + 150
        line(c, [(-1300, 900), (hx - 60, hy + 40)], 200, INK); line(c, [(-1300, 900), (hx - 60, hy + 40)], 150, rgb('C2284B')); c.arc(hx, hy, 104, 0, 2 * math.pi); fill_stroke(c, SKIN, 20); [(rr(c, hx + 6 + i * 4, hy - 92 + i * 36, 106, 40, 20), fill_stroke(c, SKIN, 13)) for i in range(3)]; c.restore()
    vignette(c, .5)
def s_same(c, t, u, d):
    a, b, e = A('n8f', 0) - .05, A('n8f', 2) - .1, A('n8f', 4) - .1; vgrad(c, [(0, '6FA6DC'), (1, 'FFE0B8')]); k = ease((t - b) / .4) if t > b else 0
    for i, x in enumerate((440, 1480)):
        c.save(); c.translate(x, 430); c.rotate((-.045, .045)[i]); c.scale(.86, .86); rr(c, -400, -330, 800, 660, 20); fill_stroke(c, PAPER, 14); [line(c, [(-360, -190 + j * 84), (360, -190 + j * 84)], 3, rgb('9DB4DC'), .5) for j in range(6)]
        if i == 0: written(c, L['r4'], 0, -340, -170, 92, 690, 1.30, breaks=(2, 5, 8), done=True)
        else: scrawl(c, "DON'T", -300, -110, 190, seed=3); scrawl(c, 'WALK', -280, 100, 195, seed=5); scrawl(c, 'OUT', -200, 296, 200, seed=9)
        c.restore()
    if k > 0:
        y = lerp(1300, 560, out_back((t - b) / .45, 1.1)); up = ease((t - e) / .4) if t > e else 0
        ruth(c, CX, y, 175, t, (-1.75, lerp(3.4, 1.5, up), 1), (1.75, lerp(3.4, 1.5, up), -1), mood='grin' if t > e + .2 else 'soft', look=(0, 0))
        if up > .02: glove(c, CX - 1.75 * 175, y + 1.5 * 175 - 70, 105, .12, 1, -1, False); glove(c, CX + 1.75 * 175, y + 1.5 * 175 - 70, 105, .06, 0, -1, False)
    vignette(c, .3)
def s_crew(c, t, u, d):
    fb = A('r8d', 5) - .15
    if t < fb:
        k = ease(u / 1.2); blit(c, peaks('dawn'), -190, -80); P = TOP['dawn']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((200, 800, 460), (1750, 820, 520)))]
        with Look(c, 900, 700, 1.25): blit(c, peaks('dawn'), -190, -80); [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((200, 800, 460), (1650, 820, 480)))]; blower(c, lerp(200, 420, k), 930, 760, t, .0, 1, 0, driver=False); [person(c, x, 940, 300, lambda c, a, b, r: ruth_head(c, a, b, r, mood='calm', look=(.8, .5), braid=False, young=True), 'FF7A2E', stripe='E9F26A', lean=.2, hands=((.16, .12), (.22, .14))) for x in (900,)]; c.save(); c.translate(1130, 930); c.rotate(-1.35); person(c, 0, 0, 1, lambda *a: None, 'C2284B') if 0 else None; c.restore(); sx = 1120; oval(c, sx, 930, 210, 44); fillc(c, 'FFFFFF', .9); rr(c, sx - 120, 846, 260, 84, 40); fill_stroke(c, rgb('3E5FB8'), 11); ruth_head(c, sx - 150, 872, 52, mood='soft', look=(.2, -.6), hat=False, young=True, tilt=-.5)
        c.set_source_rgba(.95, .75, .55, .12); c.paint(); vignette(c, .5, (.10, .05, .08))
    else: ruthshot(c, t, t - fb, d, 'r8d', 'grin', (.5, 0), 960, left=(-1.5, 1.9, 1), right=(1.5, 1.9, -1))
def leaves(c, t, n=26):
    for i in range(n): v = (t * .10 + i * .137) % 1; x = (i * 211 + 160 * math.sin(t * .7 + i) - 120 * v * 3) % (W + 100) - 50; c.save(); c.translate(x, -40 + (H + 80) * v); c.rotate(t * 1.4 + i); c.scale(1, .5 + .5 * abs(math.sin(t * 2 + i))); oval(c, 0, 0, 17, 10); fillc(c, ('E8553F', 'FFC23D', 'C9702E')[i % 3]); c.restore()
def fallyard(c, t):
    P = dict(TOP['sun']); 
    def bg(c):
        vgrad(c, [(0, '6FB3E8'), (.55, 'FFE3B8'), (1, 'FFD9A0')], 0, 760); F = dict(lit='D9C4C9', sha='A98FA8', rock='8E7596'); [peak(c, x, 690 - h_, h_ * 1.1, h_ * 1.2, 730, F, i) for i, (x, h_) in enumerate(((180, 380), (700, 300), (1250, 460), (1780, 330)))]; c.rectangle(0, 700, W, 500); grad(c, 0, 700, 0, H, ((0, 'D9A85A'), (1, 'A8743E'))); c.fill()
        for i in range(34): x = i * 60; flat_(c, x, 716, 120 + (i * 37) % 70, rgb(('C9702E', '8A9E4A', 'E0953A', '5E8A4E')[i % 4]), i)
    blit(c, once(('fallyard',), W, H, bg, False)); cabin_out(c, 1330, 860, 860, t, 0, 0, 0, 0, 'sun', 0, 0, .0, drift=False)
def flat_(c, x, y, s, col, seed): __import__('assets').pine(c, x, y, s, col, seed)
def pickup(c, x, y, s, t, n=4, sag=0.0, driver=True):
    c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 14; col = rgb('4C8BE8'); b = 16 * sag + 3 * math.sin(t * 15)
    for wx in (-290, 300): c.arc(wx, -84, 92, 0, 2 * math.pi); fill_stroke(c, rgb('2A2C52'), lw); c.arc(wx, -84, 40, 0, 2 * math.pi); fill_stroke(c, rgb('C9D0EE'), lw * .7)
    c.translate(0, b)
    for i in range(n): bundle(c, -430 + (i % 4) * 118, -250 - 0 * (i // 4), 124)
    rr(c, -500, -290, 480, 190, 16); fill_stroke(c, col, lw); [line(c, [(-470 + i * 110, -270), (-470 + i * 110, -120)], 7, INK, .4) for i in range(5)]; c.new_path(); c.move_to(-20, -110); c.line_to(-20, -430); c.curve_to(-10, -470, 30, -480, 60, -480); c.line_to(190, -480); c.curve_to(240, -476, 270, -400, 300, -310); c.line_to(440, -286); c.curve_to(486, -270, 496, -200, 490, -110); c.close_path(); fill_stroke(c, col, lw); poly(c, [(24, -320), (24, -430), (180, -430), (236, -320)]); fill_stroke(c, rgb('BFE1FA'), lw * .8)
    c.save(); poly(c, [(24, -320), (24, -430), (180, -430), (236, -320)]); c.clip(); ruth_head(c, 128, -354, 50, look=(.8, 0), braid=False) if driver else None; c.restore(); rr(c, 456, -262, 38, 52, 12); fill_stroke(c, SUN_L, lw * .7); [c.arc(wx, -84 - b, 108, math.pi, 2 * math.pi) or c.set_source_rgb(*INK) or c.set_line_width(16) or c.stroke() for wx in (-290, 300)]; c.restore()
def s_fall(c, t, u, d):
    k = ease(clamp(u / 1.5)); st = A('n8g', 6) - .1
    with Look(c, CX, 540, 1.03 + .03 * u / d):
        fallyard(c, t); pickup(c, lerp(-300, 520, k), 990, 760, t if k < 1 else 0, 4 - sum(t > st + i * .42 for i in range(4)) if t > st else 4, driver=t <= st)
        if t > st: n = sum(t > st + i * .42 for i in range(4)); [bundle(c, 1000 - 62 + (i % 2) * 124, 862 - (i // 2) * 88, 122) for i in range(n)]; person(c, 860, 960, 400, lambda c, x, y, r: ruth_head(c, x, y, r, mood='soft', look=(.8, .2)), '4C9C94', hands=((.12, .06), (.22 + .04 * math.sin(t * 15), .04)), lean=.12)
        leaves(c, t)
    vignette(c, .3)
def s_truck(c, t, u, d):
    with Look(c, 720, 690, 1.40 + .05 * u / d): fallyard(c, t); pickup(c, 640, 960, 800, 0, 4, 1.6); leaves(c, t, 16)
    stamp(c, 'MAX 4', 1440, 380, 150, u - .25, SUN, .06); vignette(c, .3)
def s_help(c, t, u, d):
    T_ = [A('n8h', i) - .06 for i in range(7)]; n = sum(t > a for a in T_); b = max(0, 1 - (t - T_[n - 1]) * 5) if n else 0
    with Look(c, lerp(880, 930, u / d), 700, 1.42 + .05 * u / d):
        yard2(c, t); [bundle(c, 830 + (i % 2) * 128 + (64 if i // 2 == 3 else 0), 930 - (i // 2) * 92 - (30 * b if i == n - 1 else 0), 126) for i in range(n)]
        sw = .10 * math.sin(t * 7); coat = lambda c, x, y, r: ruth_head(c, x, y, r, mood='grin', look=(.8, 0)); person(c, 660, 950, 400, coat, 'FF7A2E', stripe='E9F26A', hands=((.10, .05 + sw), (.22, .03 + sw)), lean=.10); he(c, 1150, 950, 370, True, mood='happy', look=(.8, 0), hands=((.10, .05 - sw), (.22, .02 - sw)), lean=.10)
        if n: text(c, str(n), 900 + 64 * (n == 7), 930 - ((n - 1) // 2) * 92 - 150 - 20 * b, 120 + 30 * b, SUN if n < 7 else EMBER, stroke=14)
        if t > T_[6] + .3: [spark4(c, 780 + (i * 73) % 330, 560 + (i * 97) % 330, 26 * abs(math.sin(t * 4 + i))) for i in range(9)]
        fx = out_back((u - d + 1.5) / .5, 1.1) if u > d - 1.5 else 0; fox(c, lerp(1500, 1360, fx), 960, 190, t, face=-1, look=(1, -.4), smug=.8, sausage=2) if fx > 0 else None
    vignette(c, .28)
def yard2(c, t): blit(c, peaks('sun'), -190, -80); P = TOP['sun']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((180, 830, 520), (1760, 830, 560), (420, 740, 300)))]; cabin_out(c, 980, 850, 900, t, 0, .10, .2, .5, 'sun', .4, .8, 0, slab=1)
def s_notes(c, t, u, d):
    o = L['n8i']; z = ease(ramp(t, A('n8i', 13) - .3, A('n8i', 15) + .3)); w6, w7 = A('n8i', 15), A('n8i', 23)
    def left_(c): text(c, 'NIGHT 5', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True); page5(c)
    def right_(c):
        text(c, 'NIGHT 6', 60, 100, 62, rgb('B23A2E'), font='Patrick Hand', align='l', bold=True) if t > w6 - .1 else None; tip = written(c, o6, t, 60, 220, 92, 620, 1.25, rgb('B23A2E'), 0, (3,)); text(c, 'NIGHT 7', 60, 480, 62, rgb('B23A2E'), font='Patrick Hand', align='l', bold=True) if t > w7 - .1 else None
        c.save(); tip7 = written(c, o7, t, 60, 600, 92, 620, 1.25, rgb('B23A2E'), 0, (2,)) if t > w7 else None; c.restore(); tp = tip7 or tip; (pencil(c, tp[0] + 4, tp[1] + 4, .8, -.95) if tp and t < S1('n8i') + .2 else None)
        if t > S1('n8i') + .15: k = clamp((t - S1('n8i') - .15) / .4); c.save(); c.translate(560, 800); c.scale(k, k); head(c, 0, 0, 44, sun=1, mood='happy', halo=False, lw=5); c.restore()
    spread(c, t, left_, right_, lerp(CX, CX - 200, z), 520, lerp(1.0, 1.12, z), light=.6, hands=z < .4); vignette(c, .45)
class _O: pass
o6 = _O(); o6.words = L['n8i'].words[17:23]; o7 = _O(); o7.words = L['n8i'].words[25:29]
def s_end(c, t, u, d):
    """Morning over the cabin, the open road, seven suns, and the question."""
    q = A('end', 4) - .15; k = ease(ramp(t, q - .1, q + .5)); P = TOP['sun']
    with Look(c, lerp(1180, 1160, ease(u / 5)), lerp(720, 640, ease(u / 5)), lerp(1.55, 1.0, ease(ramp(u, 0, 4.5)))):
        blit(c, once(('pass', 'sun', False, True), 2400, 1240, lambda q_: __import__('mountain').pass_base(q_, 'sun', 0, 1), False)); cleared(c, 1640); glow(c, 480, 330, 900, SUN, .75); c.arc(480, 330, 90, 0, 2 * math.pi); fillc(c, 'FFF6D0'); cabin_out(c, 1960, 760, 300, t, .0, .25, .15, .9, 'sun', .4, .8, slab=1); [bundle(c, 1800 + (i % 4) * 22 - (11 if i > 3 else 0), 772 - (i // 4) * 17, 24) for i in range(7)]
        bx = lerp(1500, 700, clamp(u / 9)); by = 846 - (bx - 700) * .044; c.save(); c.translate(bx, 0); c.scale(-1, 1); c.translate(-bx, 0); blower(c, bx, by, 190, t, .0, .3, .6); c.restore(); he(c, 1716, 808, 118, True, mood='happy', look=(.6, 0), hands=((-.13, .19), (.18, -.16 + .05 * math.sin(t * 9))), pack=True); fox(c, 1640, 812, 62, t, face=-1, smug=.7, sausage=1)
        for i in range(3): v = (t * .10 + i / 3) % 1; bxx = 300 + 1500 * v; c.new_path(); w = 16 * math.sin(t * 9 + i); c.move_to(bxx - 26, 260 + 60 * i + w); c.curve_to(bxx - 12, 250 + 60 * i, bxx - 4, 254 + 60 * i, bxx, 262 + 60 * i); c.curve_to(bxx + 4, 254 + 60 * i, bxx + 12, 250 + 60 * i, bxx + 26, 260 + 60 * i + w); c.set_source_rgba(*INK, .6); c.set_line_width(5); c.stroke()
    n = sum(t > a for a in [A('end', 0) - .05 + i * .16 for i in range(7)]); y = lerp(210, 330, k); g = lerp(140, 216, k); r = lerp(42, 64, k); rr(c, CX - g * 3.5 - 40, y - r * 2.1, g * 7 + 80, r * 4.2, 80); c.set_source_rgba(*INK, .58 * ease(u / .3)); c.fill()
    for i in range(7):
        if i < n: v = max(0, 1 - (t - (A('end', 0) - .05 + i * .16)) * 4); wob = .28 * max(0, math.sin((t - q) * 5 - i * .9)) * k; moon_icon(c, CX + (i - 3) * g, y, r * (1 + wob * .5), gold=1, t=t, pop=.5 * v); text(c, str(i + 1), CX + (i - 3) * g, y + r * .42, r * 1.2, INK) if k > .5 else None
    if t > q: s = ease((t - q) / .3); text(c, 'WHICH NIGHT WOULD HAVE GOT YOU?', CX, y + 250, 92 * (.9 + .1 * s), PAPER, stroke=15)
    vignette(c, .22); wash(c, (.02, .02, .06), ease(ramp(t, TOTAL - .5, TOTAL - .02)))
SHOTS_3 = [(CS[6], card(6)), (A('n6a', 2) - .06, s_cold6), (A('n6a', 13) - .08, s_empty), (S0('q6') - .06, s_grill), (A('q6', 7) - .08, s_q6), (A('a6', 1) - .05, s_co), (S0('n6b') - .06, s_table), (A('n6b', 19) - .06, s_bunk), (S0('n6c') - .10, s_sorry), (S0('n6c2') - .06, s_drag), (A('n6c2', 12) - .06, s_fortup),
            (S0('n6d') - .06, s_insul), (A('n6d', 22) - .06, s_dig), (S0('n6e') - .20, s_drop), (A('n6e', 5) - .06, s_umbles), (S0('n6f') - .08, s_throat), (S0('n6g') - .06, s_layers), (A('n6g', 9) - .06, s_dance), (S0('n6h') - .20, s_dawn6),
            (CS[7], card(7)), (A('n7a', 2) - .06, s_slat), (A('n7a', 12) - .08, s_pb), (S0('n7b') - .06, s_look7), (S0('q7') - .10, s_q7), (S0('n7c') - .06, s_hold), (A('n7c', 7) - .06, s_R), (S0('n7d') - .10, s_back), (A('n7d', 4) - .08, s_coats), (S0('n7e') - .10, s_wait7), (S0('n7f') - .10, s_nobody),
            (S0('n8a') - .10, s_eight), (S0('n8b') - .10, s_upsnow), (S1('n8b') + .15, s_break), (S0('n8c') - .08, s_climb), (A('n8c', 4) - .06, s_looks), (S0('r8a') - .10, s_wood), (S0('n8d') - .06, s_voice), (S0('r8a2') - .06, s_sister), (S0('n8d2') - .06, s_one), (S0('n8e') - .06, s_hand), (A('n8e', 11) - .06, s_glove),
            (S0('r8b') - .20, s_mile), (S0('r8c') - .08, s_lefthand), (S0('n8f') - .10, s_same), (S0('r8d') - .10, s_crew), (S0('n8g') - .08, s_fall), (A('n8g', 13) - .06, s_truck), (A('n8g', 20) - .08, s_help), (S0('n8i') - .08, s_notes), (S0('end') - .15, s_end)]
