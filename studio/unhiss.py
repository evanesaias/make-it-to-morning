"""Some blended voices breathe out sharply at the end of a phrase, and one hears a letter that is not there ("Good mornings."). This cuts it off; the length of the file and every word time stay as they are.
python3 unhiss.py L8 june junesoft     all lines of these voices, right after voice.py. Words that really end in a hiss (s, x, z, ch, sh, f, t) are left alone."""
import json, re, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
def ends(x, sr, th=1e-5, gap=.05):
    """Where each phrase stops (the pauses in a line are true zeros)."""
    on = np.abs(x) > th; i = np.where(on)[0]; cut = np.where(np.diff(i) > gap * sr)[0]; return [(int(i[a]), int(i[b])) for a, b in zip([0] + [q + 1 for q in cut], [*cut, len(i) - 1])]
def unhiss(x, sr, a, b):
    """Fade out before the hiss that ends x[a:b]. Returns its length in seconds (0: there was none)."""
    n = int(.005 * sr); hi = sosfilt(butter(4, 3500, 'high', fs=sr, output='sos'), x); F = range(max(a, b - int(.32 * sr)), b - n, n); r = [(i, np.sqrt((x[i:i + n] ** 2).mean()) + 1e-9, np.sqrt((hi[i:i + n] ** 2).mean()) + 1e-9) for i in F]; pk = np.abs(x[a:b]).max()
    m = max(range(len(r)), key=lambda q: r[q][2])      # the loudest moment of the hiss, then back to where it starts
    if r[m][2] < .02 * pk or r[m][2] / r[m][1] < .45: return 0.0
    j = m
    while j > 0 and r[j - 1][2] / r[j - 1][1] > .30: j -= 1
    if j == 0: return 0.0
    i0 = r[j][0]; f = int(.022 * sr); s = max(a, i0 - f); x[s:i0] *= np.linspace(1, 0, i0 - s) ** 1.2; d = (b - i0) / sr; x[i0:b + 1] = 0; return d
if __name__ == '__main__':
    ep, who = sys.argv[1], set(sys.argv[2:]); rows = json.load(open(f'audio/{ep}/lines.json'))
    for q in rows:
        if q['who'] not in who: continue
        f = f"audio/{ep}/{q['key']}.wav"; x, sr = sf.read(f); note = []
        for a, b in ends(x, sr):
            w = [w for w in q['words'] if w[1] * sr < b]; last = re.sub('[^a-z]', '', w[-1][0].lower()) if w else ''
            if re.search(r'(s|x|z|ch|sh|ce|se|f|t|d)$', last): continue
            d = unhiss(x, sr, a, b); note += [f'{last} {d * 1000:.0f} ms'] if d else []
        if note: sf.write(f, x.astype(np.float32), sr); print(q['key'], ', '.join(note))
