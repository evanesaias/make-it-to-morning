"""One shot of a long video was changed after it was drawn: draw only that stretch again and cut it into the parts, instead of drawing whole parts (45 s each) again.
python3 patch_long.py gl01 s_empty s_two:0 s_900:0 118.2-119.5     names (with :n for the n-th time that shot comes) or seconds. Then: finish_long.py gl01 "Name" press sound"""
import importlib, os, subprocess, sys
ep, todo = sys.argv[1], sys.argv[2:]; sys.argv = ['x', ep, 'x']; os.chdir(os.path.dirname(os.path.abspath(__file__))); import finish_long as F
E, r30 = F.E, F.r30; run = lambda *a: subprocess.run(a, check=True, stdin=subprocess.DEVNULL); X = ['-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000']
def span(q):
    if '-' in q and q[0].isdigit(): return tuple(r30(float(x)) for x in q.split('-'))
    n, _, i = q.partition(':'); h = [k for k, (a, f) in enumerate(E.SHOTS) if f.__name__ == n]; k = h[int(i or 0)]; return r30(E.STARTS[k] - .035), r30(E.STARTS[k + 1] + .035)
for q in todo:
    a, b = span(q)
    for i, (p0, p1) in enumerate(F.P):
        s, e = max(a, p0), min(b, p1)
        if e - s < .02: continue
        f0, f1, n = round((s - p0) * 30), round((e - p0) * 30), round((p1 - p0) * 30); new = f'out/v/{ep}-patch.mp4'; old, tmp = F.f(i), f'out/v/{ep}-tmp.mp4'; run(sys.executable, f'{ep}.py', 'render', new, str(s), str(e))
        parts = [(f'[0:v]trim=start_frame=0:end_frame={f0},setpts=PTS-STARTPTS[a]', '[a]', f0 > 0), ('[1:v]setpts=PTS-STARTPTS[b]', '[b]', True), (f'[0:v]trim=start_frame={f1}:end_frame={n},setpts=PTS-STARTPTS[c]', '[c]', f1 < n)]; use = [p for p in parts if p[2]]
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', old, '-i', new, '-filter_complex', ';'.join(p[0] for p in use) + ';' + ''.join(p[1] for p in use) + f'concat=n={len(use)}:v=1:a=0[v]', '-map', '[v]', *X, '-r', '30', tmp); m = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', tmp], capture_output=True, text=True).stdout.strip().strip(',')); assert m == n, (m, n); os.replace(tmp, old); os.remove(new); print(q, 'in part', i, f'{s:.2f} to {e:.2f}', flush=True)
