"""Finish a long video: draw it in parts (two at a time, cut where shots start), mix the sound, press it into one file under 95 MB.
python3 finish_long.py L1 "Long 1 - Snowed In"              everything -> out/<name>.mp4
python3 finish_long.py L1 "Long 1 - Snowed In" sound swap   only the sound changed: new sound under the finished picture, one minute
python3 finish_long.py L1 "Long 1 - Snowed In" 243.5 301    draw again only the parts that hold these seconds, then press
python3 finish_long.py L1 "Long 1 - Snowed In" draw         only draw (add `press` to only press)
python3 finish_long.py L1 "Long 1 - Snowed In" sound nopress   only mix the sound, while the parts are still being drawn"""
import importlib, json, os, subprocess, sys, time
ep, name, rest = sys.argv[1], sys.argv[2], sys.argv[3:]; sys.argv = ['x']; os.chdir(os.path.dirname(os.path.abspath(__file__)))
MB, AUDIO_K, PART = 89.0, 160, 45       # aim of the file size, kbit/s of sound, about how many seconds one part holds
E = importlib.import_module(ep); FPS = 30; r30 = lambda a: round(a * FPS) / FPS; TOTAL = r30(E.TOTAL)
def cuts():
    n = max(1, round(TOTAL / PART)); c = {0.0, TOTAL}
    for i in range(1, n): c.add(r30(min(E.STARTS[1:-1], key=lambda a: abs(a - TOTAL * i / n))))
    return sorted(c)
C = cuts(); P = list(zip(C, C[1:])); f = lambda i: f'out/v/{ep}-{i:02d}.mp4'; os.makedirs('out/v', exist_ok=True); run = lambda *a: subprocess.run(a, check=True, stdin=subprocess.DEVNULL)
def draw(todo):
    t0 = time.time(); live = []; todo = list(todo); print('parts', [(i, round(P[i][0], 2), round(P[i][1], 2)) for i in todo], flush=True)
    while todo or live:
        while todo and len(live) < 2: i = todo.pop(0); live.append((i, subprocess.Popen([sys.executable, f'{ep}.py', 'render', f(i), str(P[i][0]), str(P[i][1])], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)))
        time.sleep(.5)
        for q in live[:]:
            if q[1].poll() is not None: assert q[1].returncode == 0, f'part {q[0]} failed'; live.remove(q); print(f'part {q[0]} done after {time.time() - t0:.0f} s', flush=True)
def sound():
    run(sys.executable, f'audio_{ep}.py'); src = f'audio/{ep}/mix_raw.wav'; want = 'I=-14:TP=-1.8:LRA=11'
    m = subprocess.run(['ffmpeg', '-hide_banner', '-nostdin', '-i', src, '-af', f'loudnorm={want}:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = json.loads(m[m.rindex('{'):m.rindex('}') + 1]); print('measured', m['input_i'], 'LUFS, peak', m['input_tp'], ', range', m['input_lra'])
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f"loudnorm={want}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true", '-ar', '48000', f'audio/{ep}/mix.wav')
def press():
    open(f'out/v/{ep}.txt', 'w').write(''.join(f"file '{ep}-{i:02d}.mp4'\n" for i in range(len(P)))); k = int(MB * 8e3 / TOTAL - AUDIO_K); log = f'out/v/{ep}-2pass'; print('video', k, 'kbit/s', flush=True)
    vid = ['-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-b:v', f'{k}k', '-maxrate', f'{k * 6}k', '-bufsize', f'{k * 10}k', '-pix_fmt', 'yuv420p', '-g', '150', '-x264-params', 'aq-mode=3:aq-strength=0.8', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-passlogfile', log]
    src = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'out/v/{ep}.txt']; run(*src, *vid, '-pass', '1', '-an', '-f', 'null', '/dev/null')
    run(*src, '-i', f'audio/{ep}/mix.wav', '-map', '0:v', '-map', '1:a', *vid, '-pass', '2', '-c:a', 'aac', '-b:a', f'{AUDIO_K}k', '-shortest', '-movflags', '+faststart', f'out/{name}.mp4')
    run('ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames', '-of', 'compact', f'out/{name}.mp4'); s = os.path.getsize(f'out/{name}.mp4') / 1e6; print(f'{s:.1f} MB' + ('   TOO BIG: lower MB' if s > 95 else ''))
def swap():
    """Only the sound changed and the finished file is there: keep its picture, put the new sound under it. Seconds instead of ten minutes."""
    src, new = f'out/{name}.mp4', f'out/v/{ep}-swap.mp4'; run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', f'audio/{ep}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', f'{AUDIO_K}k', '-shortest', '-movflags', '+faststart', new); os.replace(new, src); print(f"{os.path.getsize(src) / 1e6:.1f} MB")
if __name__ == '__main__':
    secs = [float(a) for a in rest if a.replace('.', '', 1).isdigit()]; words = [a for a in rest if not a.replace('.', '', 1).isdigit()]
    if not rest or 'draw' in words: draw(range(len(P)))
    elif secs: draw(sorted({i for i, (a, b) in enumerate(P) for q in secs if a <= q < b}))
    if not rest or 'sound' in words: sound()
    if 'swap' in words: swap()
    elif ('draw' not in words or 'press' in words) and 'nopress' not in words: press()
