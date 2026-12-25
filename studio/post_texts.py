"""Take the texts of a video out of its posts file, ready for vidIQ.
python3 post_texts.py night-006 night-007 long-L1    -> out/post/<name>.yt.txt, .tt.txt, and one line per video with title, time, uploadId, tags and the SHA-256 of the texts"""
import re, sys, json, hashlib, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'posts'); O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'post'); os.makedirs(O, exist_ok=True)
def read(name):
    s = open(f'{P}/{name}.md').read(); yt = s.split('## YouTube')[1]; r = dict(name=name)
    r['title'] = re.search(r'\*\*Title\*\*[^\n]*\n+([^\n]+)', yt)[1].strip()
    r['yt'] = re.search(r'\*\*Description\*\*\n+(.*?)\n+\*\*Tags\*\*', yt, re.S)[1].strip(); r['tags'] = [t.strip() for t in re.search(r'\*\*Tags\*\*\n+([^\n]+)', yt)[1].split(',')]
    m = re.search(r'## TikTok\n+(.*?)\n+\*\*Settings', s, re.S); r['tt'] = m[1].strip() if m else ''
    r['upload'] = re.search(r'uploadId[^:]*: ([0-9a-f-]{36})', s)[1]; m = re.search(r'imageId[^:]*: ([0-9a-f-]{36})', s); r['image'] = m[1] if m else None; r['when'] = re.search(r'Goes out: ([^\n]+)', s)[1]; r['settings'] = re.search(r'\*\*Settings:\*\* ([^\n]+)', yt)[1]
    return r
if __name__ == '__main__':
    for n in sys.argv[1:]:
        r = read(n); H = {}
        for k in ('yt', 'tt'):
            if r[k]: b = r[k].encode(); f = os.path.abspath(f'{O}/{n}.{k}.txt'); open(f, 'wb').write(b); H[k] = f'sha256:{hashlib.sha256(b).hexdigest()}:{f} ({len(r[k])} characters)'
        print(json.dumps({**{k: r[k] for k in ('name', 'title', 'when', 'upload', 'image', 'tags', 'settings')}, 'title_len': len(r['title']), 'tags_len': len(','.join(r['tags'])), **H}, indent=1, ensure_ascii=False))
