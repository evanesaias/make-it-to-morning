"""What makes a viewer follow the channel (Evan said yes on Dec 27, 2026; the rules are in GUIDE.md, "Follow him"). For Shorts from Night 32 on and long videos from L6 on.
night_tag(c, n, t): "NIGHT 32" right under the clock, in every Short, from the first frame to the last.
follow_button(c, u): the small button in the last second of a Short; u: seconds since it came. It says FOLLOW HIM, because the same file goes to YouTube, TikTok and Instagram.
subscribe_card(c, u, d): for long videos, while the one line is said that asks for it. Lower left, so the picture goes on."""
from engine import *
from assets import line
def night_tag(c, n, a=1.0, y=318):
    if a <= .01: return
    s, k = 'NIGHT', str(n); w1, w2 = tw(s, 40), tw(k, 52); w = 34 + w1 + 14 + w2 + 34; c.push_group(); rr(c, 84, y - 36, w, 72, 36); c.set_source_rgba(*INK, .82); c.fill(); text(c, s, 118, y + 14, 40, PAPER, align='l'); text(c, k, 118 + w1 + 14, y + 18, 52, SUN, align='l'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def _pop(u, d=.22): return max(0.0, out_back(min(1, u / d), 1.6)) if u > 0 else 0.0
def follow_button(c, u, x=540, y=440, word='FOLLOW HIM'):
    k = _pop(u)
    if k <= .02: return
    w = tw(word, 58) + 150; tap = 1 - .07 * math.exp(-((u - .62) / .07) ** 2); c.save(); c.translate(x, y); c.scale(k * tap, k * tap); rr(c, -w / 2, -56, w, 112, 56); fill_stroke(c, EMBER, 11); c.set_line_cap(cairo.LINE_CAP_ROUND); [line(c, P, 13, PAPER) for P in ([(-w / 2 + 48, 0), (-w / 2 + 92, 0)], [(-w / 2 + 70, -22), (-w / 2 + 70, 22)])]; text(c, word, 46, 21, 58, PAPER); c.restore()
def subscribe_card(c, u, d, x=330, y=800, word='SUBSCRIBE', small='A big night every Sunday'):
    k = _pop(u) * (1 - ease((u - d + .2) / .2))
    if k <= .02: return
    w = tw(word, 64) + 170; c.save(); c.translate(x, y); c.scale(k, k); rr(c, -w / 2, -88, w, 176, 40); fill_stroke(c, INK, 6); rr(c, -w / 2 + 18, -72, w - 36, 92, 46); fill_stroke(c, EMBER, 8); text(c, word, 0, -4, 60, PAPER); text(c, small, 0, 66, 34, SUN); c.restore()
if __name__ == '__main__':      # python3 follow.py out.jpg: how both look
    import sys
    def draw(c, t): c.set_source_rgb(.10, .14, .36); c.paint(); night_clock(c, 1380, 1290, 1830); night_tag(c, 32); follow_button(c, t)
    stills(draw, [0, .1, .62, 1.0], sys.argv[1], 4, .4)
