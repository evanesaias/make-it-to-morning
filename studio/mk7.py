"""Writes script_gg122..128 and cuts Liam's recording for them. Texts: Evan, Dec 28, 2026 (see bad-idea-greg/evan-scripts.md). H high, D deep, W whisper."""
import re, json, glob, subprocess, os
R = '/root/.claude/projects/-home-claude-make-it-to-morning/62ed843a-1a6b-5708-a37a-7d76a4f8b6ca'
PAT = {'gg122': 'HDHHDHHHDHDHHDDHD', 'gg123': 'HHDHDHHDHHDHHDDW', 'gg124': 'HHDHDHDHDHHDHD', 'gg125': 'HHDHDHHDHDHHDDW', 'gg126': 'HHDHDHHDHDHHDDHD', 'gg127': 'HHDHDHDHDHHHDD', 'gg128': 'HHDHDHDHHHDHD'}
NAME = dict(gg122='The Moving Truck', gg123='The Porta Potty', gg124='The Diaper', gg125='Code Brown', gg126='The Alley', gg127="Parents' Night", gg128='Seat Belt Sign'); STAR = dict(motherfucker='m*therf*cker', fucking='f*cking', fucked='f*cked', fuck='f*ck', shitting='sh*tting', shit='sh*t', ass='a**', dick='d*ck', balls='b*lls', bitch='b*tch', pissing='p*ssing', piss='p*ss')
SAYS = dict(shit=('', 'SH IH T'), shitting=('', 'SH IH T IH NG'), fucking=('', 'F AH K IH NG'), fuck=('', 'F AH K'), fucked=('', 'F AH K T'), motherfucker=('', 'M AH DH ER F AH K ER'), pissing=('', 'P IH S IH NG'), porta=('', 'P AO R T AH'), diapers=('', 'D AY P ER Z'), stall=('', 'S T AO L'), fixture=('', 'F IH K S CH ER'), constipated=('', 'K AA N S T AH P EY T IH D'), clinically=('', 'K L IH N IH K L IY'), turbulence=('', 'T ER B Y AH L AH N S'))
def jobs():
    """The three recordings, from the session's own record: texts, start and length of every line, and the mp3."""
    T, D, Q = {}, {}, {}
    for f in glob.glob(R + '.jsonl'):
        for l in open(f):
            o = json.loads(l); c = (o.get('message') or {}).get('content'); c = c if isinstance(c, list) else []
            for b in c:
                if b.get('type') == 'tool_use' and 'scriptLines' in (b.get('input') or {}): v = b['input']['scriptLines']; v = json.loads(v) if isinstance(v, str) else v; T[len(v)] = v
                if b.get('type') == 'tool_result':
                    q = json.dumps(b).replace('\\', ''); s = re.findall(r'"index": ?(\d+), ?"audioUrl": ?"[^"]*", ?"startSeconds": ?([\d.]+), ?"durationSeconds": ?([\d.]+)', q); a = re.search(r'saved to (/root/[^" ]+?\.mp3)', q)
                    if s and a: D[len(s)] = dict(s=[(float(x), float(y)) for _, x, y in s], f=a[1])
    return T, D
def star(t): return re.sub(r"[A-Za-z']+", lambda m: ('{%s|%s}' % (STAR[m[0].lower()], m[0])) if m[0].lower() in STAR else m[0], t)
def tidy(t):
    t = re.sub(r'\[whispers\] ', '', t); t = re.sub(r'\{([^|]*)\|([^}]*)\}([.,!?]*)', lambda m: '{%s%s|%s%s}' % (m[1], m[3], m[2], m[3]), star(t))
    return re.sub(r'twenty (seventeen|nineteen|fourteen|sixteen|twelve|eighteen)([.,])', lambda m: '{20%s%s|%s%s}' % (dict(seventeen=17, nineteen=19, fourteen=14, sixteen=16, twelve=12, eighteen=18)[m[1]], m[2], m[0][:-1], m[2]), t)
if __name__ == '__main__':
    T, D = jobs(); seq = [(47, ['gg122', 'gg123', 'gg124']), (45, ['gg125', 'gg126', 'gg127']), (13, ['gg128'])]
    for n, eps in seq:
        i = 0; txt, d = T[n], D[n]; print(n, d.get('f'), len(d['s'])); assert sum(len(PAT[e]) for e in eps) == n
        for e in eps:
            k = len(PAT[e]); L = [(f'l{j:02d}', PAT[e][j], tidy(txt[i + j])) for j in range(k)]; os.makedirs(f'audio/{e}', exist_ok=True)
            open(f'script_{e}.py', 'w').write(f"# {e.upper()}, \"{NAME[e]}\". Evan's own script (Dec 28, 2026). One friend tells it: H fast and high, D slow and deep, W a whisper. Voice: vidIQ's Liam, cut by mk7.py and liam_voice.py.\nH, D, W = 'narrator', 'deep', 'whisper'\nSAYS = {SAYS!r}\nCAST = {{}}\nLINES = [\n" + ''.join(f' ({a!r}, {b}, {c!r}),\n' for a, b, c in L) + ']\n')
            json.dump([[list(x) for x in d['s'][i:i + k]]], open(f'audio/{e}/starts.json', 'w')); subprocess.run(['cp', d['f'], f'audio/{e}/a.mp3'], check=True); i += k
        for e in eps: print(e, subprocess.run(['python3', 'liam_voice.py', e, f'audio/{e}/a.mp3'], capture_output=True, text=True).stdout.strip())
