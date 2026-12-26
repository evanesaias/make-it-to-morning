"""What every long 16:9 video shares: the week bar, chapter cards, fact tags, A or B in widescreen, chapter times for the description."""
from assets import *

def log_icon(c, x, y, s, on=1.0, burn=0.0):
    """One bundle of firewood as a small sign. on: 1 there, 0 only an outline."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100)
    for dx, dy, r in ((-22, 14, 23), (22, 14, 23), (0, -20, 23)):
        c.arc(dx, dy, r, 0, 2 * math.pi)
        if on > .5: fill_stroke(c, mix(rgb('E9B77F'), EMBER, burn), 9); c.arc(dx, dy, r * .45, 0, 2 * math.pi); c.set_source_rgb(*rgb('B5794E')); c.set_line_width(5); c.stroke()
        else: c.set_source_rgba(1, 1, 1, .38); c.set_line_width(6); c.set_dash([9, 9]); c.stroke(); c.set_dash([])
    if on > .5: line(c, [(-46, 4), (46, 0)], 13, INK); line(c, [(-46, 4), (46, 0)], 6, rgb('E8354A'))
    c.restore()
def moon_icon(c, x, y, r, gold=0.0, now=False, future=False, t=0.0, pop=0.0):
    """A night in the week bar: outline = still to come, white = tonight, gold sun = survived."""
    r *= 1 + .45 * pop
    if gold > .02:
        glow(c, x, y, r * 3.2, SUN, .45 * gold + .5 * pop); c.save(); c.translate(x, y); c.set_source_rgb(*SUN)
        for i in range(8): c.save(); c.rotate(i * math.pi / 4); rr(c, -r * .13, -r * 1.72, r * .26, r * .46, r * .13); c.fill(); c.restore()
        c.restore(); c.arc(x, y, r * lerp(.9, 1, gold), 0, 2 * math.pi); fillc(c, SUN); c.arc(x, y, r * .72, 0, 2 * math.pi); fillc(c, SUN_L)
    elif future: c.arc(x, y, r * .82, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .34); c.set_line_width(r * .20); c.stroke()
    else:
        glow(c, x, y, r * (3.0 + .3 * math.sin(t * 3)), rgb('DDE2FF'), .55); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'F1F3FF')
        for dx, dy, q in ((-.3, -.2, .2), (.3, .22, .26), (.14, -.46, .13)): c.arc(x + dx * r, y + dy * r, q * r, 0, 2 * math.pi); fillc(c, 'BCC4EA')
def week_row(c, x, y, r, gap, night, done, n=7, t=0.0, pop=None, shown=99):
    """n nights in a row, centred on x. done: how many are gold; night: which one is now (1..n, 0 for none); pop: (index, 0..1)."""
    for i in range(min(n, int(shown) + 1)):
        k = 1.0 if i < int(shown) else out_back((shown - int(shown)) , 2)
        if k > .03: moon_icon(c, x + (i - (n - 1) / 2) * gap, y, r * min(1.2, k), gold=1.0 if i < done else 0.0, future=i >= done and i != night - 1, t=t + i, pop=pop[1] if pop and pop[0] == i else 0)
def hud(c, t, night, minute, done, wood=None, a=1.0, n=7, pop=None, low=False):
    """Top of the picture: NIGHT 3 | 2:10 AM on the left, the firewood that is left, the week on the right."""
    if a <= .01: return
    if a < .999: c.push_group()
    hm, ap = fmt(minute); lab = f'NIGHT {night}' if night <= n else 'MORNING'; w1 = tw(lab, 40); w2 = tw(hm, 40); w3 = tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + 7 + w3 + 30
    rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if wood is not None:
        x0 = 44 + wd + 16; rr(c, x0, 34, 136, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); log_icon(c, x0 + 42, 70, 46, 1 if wood > 0 else 0); text(c, f'{wood}', x0 + 96, 83, 42, PAPER if wood > 0 else (EMBER if int(t * 2.2) % 2 == 0 or not low else PAPER))
    wd = n * 50 + 34; rr(c, W - 44 - wd, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); week_row(c, W - 44 - wd / 2, 68, 15.5, 50, night, done, n, t, pop)
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def big_night(c, u, n, x=560, y=560, sub=None):
    """Chapter lettering: NIGHT over a huge number."""
    k = out_back(u / .28, 1.5); g = cairo.LinearGradient(0, y - 210, 0, y + 90)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), x, y - 80, rot=-.03 * (1 - ease(u / .35))): text(c, 'NIGHT', x, y - 224, 150, PAPER, stroke=20, track=6); text(c, str(n), x, y + 112, 400, source=g, stroke=30)
def fact_tag(c, t, t0, t1, src, x=54, y=872):
    """Small sign that says where the fact comes from."""
    if not t0 <= t < t1: return
    k = out_back((t - t0) / .25, 1.4) * (1 - ease(ramp(t, t1 - .18, t1))); w = tw(src, 30) + 118
    c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); rr(c, 0, -32, w, 64, 32); c.set_source_rgba(*INK, .84); c.fill(); c.arc(34, 0, 20, 0, 2 * math.pi); fillc(c, '39C46D'); c.new_path(); c.move_to(24, 1); c.line_to(31, 9); c.line_to(45, -8); c.set_source_rgb(*PAPER); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); text(c, src, 68, 11, 30, PAPER, align='l'); c.restore()
def stamp(c, s, x, y, size, u, col=EMBER, rot=-.08, ink=INK):
    """A word that lands with a bump."""
    if u < 0: return
    k = 1 + .9 * (1 - out_cubic(u / .16)); a = clamp(u / .06); c.push_group()
    with Cam(c, k, x, y, rot=rot): text(c, s, x, y + size * .35, size, col, stroke=size * .13, stroke_col=ink)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def chapters_text(marks):
    """marks: [(seconds, name)] -> lines for the YouTube description."""
    return '\n'.join(f'{int(s + .5) // 60}:{int(s + .5) % 60:02d} {name}' for s, name in marks)      # the nearest second, or a chapter starts on the last picture of the one before
