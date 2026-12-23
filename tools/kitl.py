# kitl.py: kit horizontal 1920x1080 a partir del kit de los shorts
s=open('/home/claude/p120/sp/src/shorts/kit.tsx').read()
def r(a,b,n=None):
    global s
    assert a in s,a[:80]
    s=s.replace(a,b) if n is None else s.replace(a,b,n)
r("'./CabeMundo'","'../shorts/CabeMundo'");r("x: 540 + x * f","x: 960 + x * f");r("`540px ${c.sy}px`","`960px ${c.sy}px`");r("left: 540, top: c.sy","left: 960, top: c.sy")
r("rot = 0, sy = 930","rot = 0, sy = 560");r("x > 1080 + R * 2","x > 1920 + R * 2");r("y > 1920 + R * 3","y > 1080 + R * 3");r("width={1080} height={1920}","width={1920} height={1080}")
r("translate(${540 + Math.cos(r)","translate(${960 + Math.cos(r)");r("a, y = 960}","a, y = 560}");r("subs = 1450","subs = 905");r("left: 50, right: 50, top, textAlign","left: 160, right: 160, top, textAlign");r("fontSize: 84, lineHeight: 1.05, color: '#fff', WebkitTextStroke: `16px","fontSize: 62, lineHeight: 1.05, color: '#fff', WebkitTextStroke: `14px");r("n + w.length > 19","n + w.length > 34")
r("[...segs, {a: fin - 0.82, d: 0.8, dip: 0.12, f: () => ini(0)}]","[...segs]");r("Math.min(t - s.a, 8)","Math.min(t - s.a, 16)")
r("v: number; h: number; top?: number;","v: number; h: number; top?: number; left?: number; w?: number;");r("({v, h, top = 104, children})","({v, h, top = 104, left = 40, w = 1000, children})");r("left: 40, top, width: 1000, height: h","left, top, width: w, height: h")
i=s.index("  {T.TS.map((m) => <Sequence key");j=s.index("</AbsoluteFill>;};",i);s=s[:i]+s[j:]
# las bolas hablan con bocadillo; abajo solo va el narrador
r("q.t1 + 0.12); if (!m) return null;","q.t1 + 0.12); if (!m || m.quien !== 'nar') return null;")
r("  return <div style={{opacity: o.op ?? 1}}>","  return <div style={{opacity: o.op ?? 1}}>{h && !o.mudo && <Boca T={T} t={t} m={h} x={x} y={y - R * 1.55} R={R} />}")
r("export type OpB = {","export type OpB = {mudo?: boolean; ")
s=s.replace("export const Bicho: React.FC","""const Boca: React.FC<{T: Tiempos; t: number; m: T; x: number; y: number; R: number}> = ({T, t, m, x, y, R}) => {const e = back((t - m.t0) / 0.22) * (1 - suave((t - m.t1 + 0.02) / 0.08)), n = m.texto.length, w = Math.min(620, 70 + n * 23), cx = cl(x, w / 2 + 40, 1880 - w / 2), by = cl(y, 190, 900), ws = m.texto.split(' '), pal = T.PAL[m.id]; return <div style={{position: 'absolute', left: cx, top: by, zIndex: 50, transform: `translate(-50%,-100%) scale(${e})`, transformOrigin: `${cl(50 + ((x - cx) / w) * 100, 5, 95)}% 100%`}}><div style={{width: w, background: '#fff', border: `7px solid ${O}`, borderRadius: 34, padding: '16px 22px 14px', boxSizing: 'border-box', textAlign: 'center', fontFamily: 'Rubik', fontWeight: 900, fontSize: 44, lineHeight: 1.12, color: O, boxShadow: '0 12px 22px rgba(0,0,0,.3)'}}>{ws.map((q, i) => <span key={i} style={{color: t >= m.t0 + pal[i] - 0.04 && t < m.t0 + (pal[i + 1] ?? 99) ? '#d42a2a' : O}}>{q} </span>)}</div><svg width={60} height={40} style={{position: 'absolute', left: cl(w / 2 + x - cx - 30, 30, w - 90), top: 'calc(100% - 8px)'}}><path d="M8,0L30,34L52,0" fill="#fff" stroke={O} strokeWidth={7} strokeLinejoin="round" /></svg></div>;};
export const Bicho: React.FC""",1)
s=s.replace("export const tiempos = (","""export const tiemposL = (J: any): Tiempos => {const TS: T[] = J.msgs.map((m: any) => ({id: m.id, quien: m.quien, cara: m.cara, texto: m.texto, t0: m.t0, t1: m.t0 + m.d})), PAL = Object.fromEntries(J.msgs.map((m: any) => [m.id, m.w])), L = (id: string) => {const x = TS.find((m) => m.id === id); if (!x) throw new Error('sin frase ' + id); return x;}, hab = (t: number) => TS.find((m) => t >= m.t0 && t <= m.t1); return {TS, L, W: (id, n) => L(id).t0 + (PAL[id][n] ?? 0), FIN: J.fin, DUR: Math.ceil(J.fin * FPS), PAL, hab, habla: (id, t) => {const h = hab(t); return h?.quien === id ? h : null;}, boca: (t) => cl(0.4 + 0.35 * Math.sin(t * 23) + 0.25 * Math.sin(t * 37 + 1), 0.06), SN: 'largo'};};
export const tiempos = (""",1)
open('/home/claude/p120/sp/src/largo/kitL.tsx','w').write(s);print('ok')
