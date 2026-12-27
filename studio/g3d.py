"""A small low-poly 3D kit: flat facets, one sun with shadows, one lamp, signs drawn with cairo. Runs without a graphics card (Mesa llvmpipe through EGL).
put(prim, M, color) and pic(key, draw, M) collect a frame; Frame.shoot(cam, light) draws it and gives back an RGB picture."""
import math, numpy as np, cairocffi as cairo, moderngl
import sys; W, H = (1920, 1080) if "widescreen" in sys.modules else (1080, 1920)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, k): return a + (b - a) * k
def lerp3(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def ramp(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def ease(k): k = clamp(k); return k * k * (3 - 2 * k)
def out(k, p=3): return 1 - (1 - clamp(k)) ** p
def back(k, s=1.7): k = clamp(k) - 1; return 1 + (s + 1) * k ** 3 + s * k * k
# ---------- matrices (column vectors, numpy 4x4) ----------
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = x, y, z; return m
def S(x, y=None, z=None): return np.diag([x, x if y is None else y, x if z is None else z, 1.0])
def _r(a, i, j): m = np.eye(4); c, s = math.cos(a), math.sin(a); m[i, i] = m[j, j] = c; m[i, j] = -s; m[j, i] = s; return m
def RX(a): return _r(a, 1, 2)
def RY(a): return _r(a, 2, 0)
def RZ(a): return _r(a, 0, 1)
def at(M, p): return tuple((M @ np.array([*p, 1.0]))[:3])
def along(a, b, r, r2=None):
    """A stick from a to b: the y axis of a unit cylinder is laid on the line."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); y = d / L if L > 1e-6 else np.array([0, 1.0, 0]); h = np.array([0, 0, 1.0]) if abs(y[2]) < .9 else np.array([1.0, 0, 0]); x = np.cross(y, h); x /= np.linalg.norm(x); z = np.cross(x, y); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = x * r, y * L, z * (r if r2 is None else r2), (a + b) / 2; return m
def look(eye, to, up=(0, 1, 0)):
    f = np.array(to, float) - eye; f /= np.linalg.norm(f); s = np.cross(f, up); s /= np.linalg.norm(s); u = np.cross(s, f); m = np.eye(4); m[0, :3], m[1, :3], m[2, :3] = s, u, -f; m[:3, 3] = -m[:3, :3] @ np.array(eye, float); return m
def persp(fov, asp, n=.05, f=160): q = 1 / math.tan(math.radians(fov) / 2); m = np.zeros((4, 4)); m[0, 0], m[1, 1], m[2, 2], m[2, 3], m[3, 2] = q / asp, q, (f + n) / (n - f), 2 * f * n / (n - f), -1; return m
def ortho(r, n, f): m = np.eye(4); m[0, 0] = m[1, 1] = 1 / r; m[2, 2], m[2, 3] = -2 / (f - n), -(f + n) / (f - n); return m
# ---------- unit shapes, as loose triangles ----------
def _faces(V, F): return np.array([V[i] for f in F for k in range(1, len(f) - 1) for i in (f[0], f[k], f[k + 1])], 'f4')
def _box(tx=1.0, tz=1.0, cut=0.0):
    if not cut: V = [(x * .5 * (tx if y > 0 else 1), y * .5, z * .5 * (tz if y > 0 else 1)) for y in (-1, 1) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return _faces(V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    c = .5 - cut; R = [(-c, -.5), (c, -.5), (.5, -c), (.5, c), (c, .5), (-c, .5), (-.5, c), (-.5, -c)]; k = c / .5; L = [(y, s) for y, s in ((-.5, k), (-c, 1), (c, 1), (.5, k))]; V = [(x * s, y, z * s) for y, s in L for x, z in R]
    return _faces(V, [tuple(range(8)), tuple(range(24, 32))] + [(j * 8 + i, j * 8 + (i + 1) % 8, (j + 1) * 8 + (i + 1) % 8, (j + 1) * 8 + i) for j in range(3) for i in range(8)])
def _ico(n):
    p = (1 + 5 ** .5) / 2; V = [np.array(v, float) / math.hypot(1, p) for v in ((-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1))]
    F = [[V[i] for i in f] for f in ((0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1))]
    for _ in range(n):
        G = []
        for a, b, c in F: ab, bc, ca = [(p + q) / np.linalg.norm(p + q) for p, q in ((a, b), (b, c), (c, a))]; G += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]
        F = G
    return np.array(F, 'f4').reshape(-1, 3)
def _cyl(n, top=1.0): V = [(math.cos(2 * math.pi * i / n) * r, y, math.sin(2 * math.pi * i / n) * r) for y, r in ((-.5, 1), (.5, top)) for i in range(n)]; return _faces(V, [tuple(range(n))] + ([tuple(range(n, 2 * n))] if top > 0 else []) + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])
def _roof(): V = [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5), (-.5, 1, 0), (.5, 1, 0)]; return _faces(V, [(0, 1, 2, 3), (0, 1, 5, 4), (3, 2, 5, 4), (0, 3, 4), (1, 2, 5)])
def _patch(n=8, ax=62, ay=62):
    """A piece of a ball that faces +z, for a face."""
    P = lambda u, v: (math.sin(math.radians(u * ax)) * math.cos(math.radians(v * ay)), math.sin(math.radians(v * ay)), math.cos(math.radians(u * ax)) * math.cos(math.radians(v * ay))); A = []
    for i in range(n):
        for j in range(n):
            q = [((i + a) / n, (j + b) / n) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            for k in (0, 1, 2, 0, 2, 3): u, v = q[k]; A.append((*P(2 * u - 1, 2 * v - 1), u, v))
    return np.array(A, 'f4')
PRIMS = dict(box=_box(), soft=_box(cut=.14), taper=_box(.72, .72), wedge=_box(1, .35), ball=_ico(1), ball2=_ico(2), rock=_ico(0), cyl=_cyl(10), cyl6=_cyl(6), cyl20=_cyl(20), cone=_cyl(8, 0), cone20=_cyl(20, 0), bell=_cyl(10, .62), bell2=_cyl(10, .80), roof=_roof())
VS = '''#version 330
uniform mat4 PV; in vec3 p; in vec4 m0; in vec4 m1; in vec4 m2; in vec4 m3; in vec4 col; out vec3 wp; flat out vec4 c;
void main(){ vec4 w = mat4(m0,m1,m2,m3)*vec4(p,1); wp=w.xyz; c=col; gl_Position=PV*w; }'''
LIGHT = '''uniform mat4 SM; uniform sampler2DShadow sh; uniform vec3 sun, sunc, ambs, ambg, eye, fog, lampp, lampc; uniform float fogd, lampr;
float shade(vec3 w, vec3 n){ vec4 q=SM*vec4(w+n*.03,1); vec3 s=q.xyz/q.w*.5+.5; if(any(lessThan(s,vec3(0)))||any(greaterThan(s,vec3(1)))) return 1.; float a=0.; for(int i=-1;i<2;i++) for(int j=-1;j<2;j++) a+=texture(sh,vec3(s.xy+vec2(i,j)/2048.*1.1,s.z-.0012)); return a/9.; }
vec3 lit(vec3 c, float e, vec3 w){ vec3 n=normalize(cross(dFdx(w),dFdy(w))); vec3 v=normalize(eye-w); if(dot(n,v)<0.) n=-n; float d=max(dot(n,sun),0.); if(d>0.) d*=shade(w,n);
 vec3 l=mix(ambg,ambs,n.y*.5+.5)+sunc*d; vec3 t=lampp-w; float r=length(t); l+=lampc*max(dot(n,t/r)*.7+.3,0.)*pow(max(1.-r/lampr,0.),1.5); vec3 o=mix(c*l,c,e); float f=1.-exp(-max(length(eye-w)-14.,0.)*fogd); return mix(o,fog,clamp(f,0.,1.)*(1.-e*.5)); }'''
FS = '#version 330\n' + LIGHT + 'in vec3 wp; flat in vec4 c; out vec4 o; void main(){ o=vec4(pow(lit(c.rgb,c.a,wp),vec3(.92)),1); }'
VT = '#version 330\nuniform mat4 PV, M; in vec3 p; in vec2 uv; out vec3 wp; out vec2 u; void main(){ vec4 w=M*vec4(p,1); wp=w.xyz; u=uv; gl_Position=PV*w; }'
FT = '#version 330\n' + LIGHT + 'uniform sampler2D tx; uniform float em; in vec3 wp; in vec2 u; out vec4 o; void main(){ vec4 q=texture(tx,u); if(q.a<.02) discard; o=vec4(pow(lit(q.rgb/max(q.a,.001),em,wp),vec3(.92)),q.a); }'
class Kit:
    def __init__(k):
        k.g = g = moderngl.create_context(standalone=True, backend='egl'); k.p = g.program(VS, FS); k.pd = g.program(VS, '#version 330\nin vec3 wp; flat in vec4 c; void main(){}'); k.pt = g.program(VT, FT)
        k.ps = g.program('#version 330\nin vec2 p; out vec2 u; void main(){u=p*.5+.5; gl_Position=vec4(p,1,1);}', '#version 330\nuniform vec3 a,b; in vec2 u; out vec4 o; void main(){o=vec4(mix(a,b,smoothstep(.25,1.,u.y)),1);}'); k.sky = g.vertex_array(k.ps, [(g.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), '2f', 'p')])
        q = np.array([(x, y, 0, x + .5, y + .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, -.5), (.5, .5), (-.5, .5))], 'f4'); k.quad, k.face = [g.vertex_array(k.pt, [(g.buffer(a.tobytes()), '3f 2f', 'p', 'uv')]) for a in (q, _patch())]
        k.sd = g.depth_texture((2048, 2048)); k.sd.compare_func = '<='; k.sf = g.framebuffer(depth_attachment=k.sd); k.ms = g.framebuffer([g.renderbuffer((W, H), 4, samples=4)], g.depth_renderbuffer((W, H), samples=4)); k.fb = g.framebuffer([g.renderbuffer((W, H), 4)]); k.tex = {}; k.clear()
    def clear(k): k.inst, k.pics = {}, []
    def put(k, prim, M, col, e=0.0): k.inst.setdefault(prim, []).append(np.concatenate([M.T.ravel(), (*col[:3], e)]))
    def picture(k, key, draw, w=512, h=512):
        if key not in k.tex: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4)[::-1, :, [2, 1, 0, 3]].copy(); t = k.g.texture((w, h), 4, a.tobytes()); t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); t.anisotropy = 8; k.tex[key] = t
        return k.tex[key]
    def pic(k, key, draw, M, w=512, h=512, e=0.0, face=False): k.pics.append((k.picture(key, draw, w, h), M, e, face))
    def shoot(k, eye, to, fov=38, light=None, reach=9.0, roll=0.0):
        L = {**DAY, **(light or {})}; g = k.g; sun = np.array(L['sun'], float); sun /= np.linalg.norm(sun); eye = np.array(eye, float); V = look(eye, to); V = RZ(roll) @ V if roll else V; PV = persp(fov, W / H) @ V; mid = np.array(L.get('mid') or to, float); SM = ortho(reach, 1, 80) @ look(mid + sun * 40, mid, (0, 0, 1) if abs(sun[1]) > .98 else (0, 1, 0))
        fl = lambda m: m.T.astype('f4').tobytes()
        g.enable(moderngl.DEPTH_TEST); g.disable(moderngl.BLEND); k.sf.use(); k.sf.clear(depth=1.0); k.pd['PV'].write(fl(SM))
        for p, l in k.inst.items(): k._raw(p, k.pd, len(l))
        k.ms.use(); k.ms.clear(0, 0, 0, 1, depth=1.0); g.disable(moderngl.DEPTH_TEST); k.ps['a'].value, k.ps['b'].value = L['low'], L['high']; k.sky.render(); g.enable(moderngl.DEPTH_TEST); k.sd.use(0)
        for P in (k.p, k.pt):
            P['PV'].write(fl(PV)); P['SM'].write(fl(SM)); P['sh'].value = 0
            for u, v in (('sun', tuple(sun)), ('sunc', L['sunc']), ('ambs', L['ambs']), ('ambg', L['ambg']), ('eye', tuple(eye)), ('fog', L['low']), ('lampp', L['lampp']), ('lampc', L['lampc']), ('fogd', L['fogd']), ('lampr', L['lampr'])): P[u].value = v
        for p, l in k.inst.items(): k._raw(p, k.p, len(l))
        g.enable(moderngl.BLEND); g.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA; k.pt['tx'].value = 1; g.polygon_offset = -1.5, -3.0
        for t, M, e, f in sorted(k.pics, key=lambda q: -np.linalg.norm(q[1][:3, 3] - eye)): t.use(1); k.pt['M'].write(fl(M)); k.pt['em'].value = e; (k.face if f else k.quad).render()
        g.polygon_offset = 0, 0; g.copy_framebuffer(k.fb, k.ms); return np.frombuffer(k.fb.read(components=3), np.uint8).reshape(H, W, 3)[::-1]
    def _raw(k, p, P, c):
        key = (p, P.glo); 
        if key not in k.tex: b = k.g.buffer(reserve=80 * 6000, dynamic=True); k.tex[key] = (b, k.g.vertex_array(P, [(k.g.buffer(PRIMS[p].tobytes()), '3f', 'p'), (b, '4f 4f 4f 4f 4f/i', 'm0', 'm1', 'm2', 'm3', 'col')], skip_errors=True))
        b, va = k.tex[key]; b.write(np.array(k.inst[p], 'f4').tobytes()); va.render(instances=c)
DAY = dict(sun=(.55, .9, .5), sunc=(.86, .78, .62), ambs=(.50, .56, .68), ambg=(.34, .32, .30), low=rgb('CDEBFA'), high=rgb('4AA8EE'), fogd=.012, lampp=(0, -50, 0), lampc=(0, 0, 0), lampr=1.0)
def fast(k):
    """For long videos: the same picture (a difference of 1 in 255 on average) in 70 percent of the time: 4 shadow samples instead of 9, square roots instead of powers. Call it once, right after the kit is made. Shorts do not use it, so they draw as before."""
    a9 = "float a=0.; for(int i=-1;i<2;i++) for(int j=-1;j<2;j++) a+=texture(sh,vec3(s.xy+vec2(i,j)/2048.*1.1,s.z-.0012)); return a/9.;"; lp = "vec3 t=lampp-w; float r=length(t); l+=lampc*max(dot(n,t/r)*.7+.3,0.)*pow(max(1.-r/lampr,0.),1.5);"; fo = "float f=1.-exp(-max(length(eye-w)-14.,0.)*fogd);"; assert all(q in LIGHT for q in (a9, lp, fo))
    L = LIGHT.replace(a9, "vec2 h=vec2(.75,-.75)/2048.*1.1; float z=s.z-.0012; return .25*(texture(sh,vec3(s.xy+h.xx,z))+texture(sh,vec3(s.xy+h.xy,z))+texture(sh,vec3(s.xy+h.yx,z))+texture(sh,vec3(s.xy+h.yy,z)));").replace(lp, "if(lampr>1.){ vec3 t=lampp-w; float r=length(t); float y=max(1.-r/lampr,0.); l+=lampc*max(dot(n,t/r)*.7+.3,0.)*y*sqrt(y); }").replace(fo, "float f=fogd>0.?1.-exp(-max(length(eye-w)-14.,0.)*fogd):0.;")
    fs = FS.replace(LIGHT, L).replace("o=vec4(pow(lit(c.rgb,c.a,wp),vec3(.92)),1);", "vec3 q=max(lit(c.rgb,c.a,wp),0.); o=vec4(mix(q,sqrt(q),.11),1);"); ft = FT.replace(LIGHT, L).replace("o=vec4(pow(lit(q.rgb/max(q.a,.001),em,wp),vec3(.92)),q.a);", "vec3 z=max(lit(q.rgb/max(q.a,.001),em,wp),0.); o=vec4(mix(z,sqrt(z),.11),q.a);")
    g = k.g; k.p, k.pt = g.program(VS, fs), g.program(VT, ft); q = np.array([(x, y, 0, x + .5, y + .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, -.5), (.5, .5), (-.5, .5))], 'f4'); k.quad, k.face = [g.vertex_array(k.pt, [(g.buffer(a.tobytes()), '3f 2f', 'p', 'uv')]) for a in (q, _patch())]
