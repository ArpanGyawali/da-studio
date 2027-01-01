import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { easeInOut, ramp, reveal, span } from "../Ep04/style";
import coast from "./coast07.json";

// Episode 07 graphics. One look for all of them: snow seen from above, dark ink, one amber mark, and that mark is always McNish.
// Every time is in seconds from the start of the shot; `cue` finds the second a phrase is spoken.
export const B = "episodes/07/";
export const INK = "#1B2632", AMBER = "#E08A1E", SNOW = "#DDE5EC", SOFT = "#5C6C7C";
export type W = [string, number][];
export type G = { k: number; say: string; w: W; line: string };
const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, "");
export const cue = (w: W, phrase: string, or = 0) => {
  const p = phrase.split(" ").map(norm);
  for (let i = 0; i + p.length <= w.length; i++) if (p.every((x, j) => w[i + j][0] === x)) return w[i][1];
  return or;
};
export const useS = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return { frame, fps, t: frame / fps, L: durationInFrames / fps, r: (at: number, s = 0.5) => ramp(frame, fps, at, s), sp: (a: number, b: number) => span(frame, fps, a, b, easeInOut) };
};
export const mix = (a: number, b: number, u: number) => a + (b - a) * u;
export const Svg: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, width: 1920, height: 1080, ...style }}>{children}</svg>
);

// ---------- snow ----------
// z = how close we are. Halving z for ever never shows an edge or a blur: four copies of the same snow take turns.
export const Snow: React.FC<{ z?: number; x?: number; y?: number }> = ({ z = 1, x = 0, y = 0 }) => {
  const N = 4;
  const p = Math.log2(Math.max(z, 1e-6));
  const layers = Array.from({ length: N }, (_, i) => {
    const e = (((p + i) % N) + N) % N;
    return { i, e, s: 0.84 * 2 ** e, o: e < 1 ? e : 1 };
  }).sort((a, b) => b.e - a.e);
  return (
    <AbsoluteFill style={{ background: SNOW, overflow: "hidden" }}>
      {layers.filter((l) => l.e < 2.2).map((l) => (
        <Img key={l.i} src={staticFile(B + "photos/snow_top.jpg")} style={{ position: "absolute", left: -320, top: -260, width: 2560, height: 1600, opacity: l.o, transform: `translate(${x}px, ${y}px) scale(${l.s}) rotate(${l.i % 2 ? 180 : 0}deg)` }} />
      ))}
      <AbsoluteFill style={{ background: "linear-gradient(155deg, rgba(255,250,240,0.25), rgba(70,98,130,0.20))" }} />
    </AbsoluteFill>
  );
};

// ---------- men and boat, seen from above; the sun is low, so shadows are long ----------
export const Man: React.FC<{ x: number; y: number; rot?: number; s?: number; who?: "mc"; walk?: number; o?: number }> = ({ x, y, rot = 0, s = 1, who, walk = 0, o = 1 }) => {
  const st = Math.sin(walk * 7) * 7;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
      <g transform="rotate(24)"><path d="M -8 -13 Q 60 -11 118 -5 Q 128 0 118 5 Q 60 11 -8 13 Z" fill="rgba(42,62,90,0.42)" /></g>
      <g transform={`rotate(${rot})`}>
        <ellipse cx={st} cy={-7} rx={11} ry={5} fill={INK} />
        <ellipse cx={-st} cy={7} rx={11} ry={5} fill={INK} />
        <ellipse cx={0} cy={0} rx={11.5} ry={20} fill={who ? AMBER : INK} stroke={INK} strokeWidth={who ? 2.5 : 0} />
        <circle cx={4} cy={0} r={8.5} fill={who ? "#F6B45C" : "#3A4A5A"} stroke={INK} strokeWidth={2} />
      </g>
    </g>
  );
};
export const Boat: React.FC<{ x: number; y: number; s?: number; rot?: number }> = ({ x, y, s = 1, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M -170 10 Q -70 70 40 74 Q 150 62 210 32 Q 130 -20 -170 0 Z" fill="rgba(42,62,90,0.40)" transform="translate(16 12)" />
    <path d="M -180 0 Q -90 -52 0 -52 Q 90 -52 180 0 Q 90 52 0 52 Q -90 52 -180 0 Z" fill="#E9E4D8" stroke={INK} strokeWidth={5} />
    <path d="M -160 0 Q -80 -40 0 -40 Q 80 -40 160 0 Q 80 40 0 40 Q -80 40 -160 0 Z" fill="#6E5B45" stroke={INK} strokeWidth={2} />
    {[-90, -30, 30, 90].map((q) => { const h = Math.abs(q) > 60 ? 21 : 34; return <rect key={q} x={q - 8} y={-h} width={16} height={2 * h} fill="#C9B48F" stroke={INK} strokeWidth={2} />; })}
    <path d="M -160 0 H 160" stroke={INK} strokeWidth={2} opacity={0.5} />
  </g>
);
export const Steps: React.FC<{ a: [number, number]; b: [number, number]; u: number; s?: number }> = ({ a, b, u, s = 1 }) => {
  const d = Math.hypot(b[0] - a[0], b[1] - a[1]);
  const n = Math.floor(d / (26 * s));
  const an = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const deg = (an * 180) / Math.PI;
  return (
    <>
      {Array.from({ length: n }, (_, i) => {
        if (i / n > u) return null;
        const side = (i % 2 ? 7 : -7) * s;
        const x = mix(a[0], b[0], i / n) - Math.sin(an) * side;
        const y = mix(a[1], b[1], i / n) + Math.cos(an) * side;
        return <ellipse key={i} cx={x} cy={y} rx={7 * s} ry={3.6 * s} transform={`rotate(${deg} ${x} ${y})`} fill="rgba(42,62,90,0.38)" />;
      })}
    </>
  );
};

// ---------- words ----------
export const Ink: React.FC<{ text: string; at?: number; y?: number; size?: number; color?: string; x?: number; align?: "left" | "center" | "right" }> = ({ text, at = 0.3, y = 900, size = 64, color = INK, x = 960, align = "center" }) => {
  const { r } = useS();
  const place: React.CSSProperties = align === "left" ? { left: x } : align === "right" ? { right: 1920 - x } : { left: x - 900, width: 1800 };
  return <div style={{ position: "absolute", ...place, textAlign: align, top: y, fontFamily: DATA_FONT, fontWeight: 800, fontSize: size, letterSpacing: 3, color, textShadow: "0 0 26px rgba(232,239,245,0.95), 0 0 8px rgba(232,239,245,0.9)", ...reveal(r(at, 0.45)) }}>{text}</div>;
};
export const note: React.CSSProperties = { position: "absolute", left: 90, bottom: 62, padding: "8px 18px 9px", background: "rgba(27,38,50,0.82)", borderLeft: `3px solid ${AMBER}`, fontFamily: DATA_FONT, fontSize: 30, color: "#EAF1F7" };

// ---------- map (polar stereographic, km nearly true near the ship). Coast: Natural Earth, public domain ----------
const rad = Math.PI / 180;
export const CAMP: [number, number] = [-52, -67];
const raw = (lon: number, lat: number): [number, number] => {
  const q = 2 * Math.tan(((90 + lat) * rad) / 2) * 6371;
  return [q * Math.sin((lon - CAMP[0]) * rad), -q * Math.cos((lon - CAMP[0]) * rad)];
};
const C0 = raw(CAMP[0], CAMP[1]);
// K = pixels per km; the camp sits at (cx, cy)
export const xy = (lon: number, lat: number, K: number, cx = 960, cy = 540): [number, number] => {
  const p = raw(lon, lat);
  return [cx + (p[0] - C0[0]) * K, cy + (p[1] - C0[1]) * K];
};
export const Coast: React.FC<{ K: number; cx?: number; cy?: number }> = ({ K, cx = 960, cy = 540 }) => {
  const d = (list: number[][][]) => list.map((p) => p.map((q, i) => { const c = xy(q[0], q[1], K, cx, cy); return `${i ? "L" : "M"}${c[0].toFixed(1)} ${c[1].toFixed(1)}`; }).join("") + "Z").join("");
  const land = d(coast.weddell_land as number[][][]);
  return (
    <Svg>
      <path d={d(coast.weddell_shelf as number[][][])} fill="#C3CFDA" stroke={SOFT} strokeWidth={1.5} />
      <path d={land} fill="rgba(42,62,90,0.35)" transform="translate(10 12)" />
      <path d={land} fill="#8D9CAA" stroke={INK} strokeWidth={3} strokeLinejoin="round" />
    </Svg>
  );
};
export const Dot: React.FC<{ x: number; y: number; t: number }> = ({ x, y, t }) => {
  const p = (t * 0.7) % 1;
  return <><circle cx={x} cy={y} r={12 + p * 60} fill="none" stroke={INK} strokeWidth={3} opacity={1 - p} /><circle cx={x} cy={y} r={10} fill={INK} /></>;
};

// ---------- cracks ----------
type Crack = { d: string; w: number; a: number };
const branch = (out: Crack[], s: string, x: number, y: number, dir: number, len: number, w: number, a: number, deep: number) => {
  const p: [number, number][] = [[x, y]];
  for (let i = 0; i < 16; i++) {
    const q = dir + (random(s + i) - 0.5) * 1.7;
    const last = p[p.length - 1];
    p.push([last[0] + (Math.cos(q) * len) / 16, last[1] + (Math.sin(q) * len) / 16]);
  }
  out.push({ d: p.map((q, i) => `${i ? "L" : "M"}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(""), w, a });
  if (deep) for (const k of [4, 8, 12]) branch(out, s + "b" + k, p[k][0], p[k][1], dir + (random(s + "d" + k) > 0.5 ? 1 : -1) * (0.6 + random(s + "e" + k) * 0.7), len * 0.42, w * 0.55, a + 0.13 * (k / 4), deep - 1);
};
export const Cracks: React.FC<{ u: number; from?: "right" | "mid"; wide?: number }> = ({ u, from = "right", wide = 1 }) => {
  const all = React.useMemo(() => {
    const out: Crack[] = [];
    if (from === "right") [80, 330, 560, 800, 1010].forEach((y, i) => branch(out, "r" + i, 1960, y, Math.PI + (random("q" + i) - 0.5) * 0.5, 760 + random("l" + i) * 260, 11, i * 0.06, 2));
    else [0.2, 1.4, 2.5, 3.7, 4.9].forEach((a, i) => branch(out, "m" + i, 960 + (random("x" + i) - 0.5) * 300, 540 + (random("y" + i) - 0.5) * 200, a, 1150, 15, i * 0.05, 2));
    return out;
  }, [from]);
  return (
    <Svg>
      {all.map((c, i) => {
        const v = interpolate(u, [Math.min(c.a, 0.65), Math.min(1, c.a + 0.5)], [0, 1], clamp);
        return v <= 0 ? null : <path key={i} d={c.d} pathLength={1} fill="none" stroke="#20384C" strokeWidth={c.w * wide * (0.3 + 0.7 * v)} strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - v} />;
      })}
    </Svg>
  );
};

// ---------- o21, o30: a dot in white ----------
const DotLand: React.FC<G> = ({ say, w }) => {
  const { t, L, sp } = useS();
  const K = mix(1.9, 1.62, t / L), cx = 1290, cy = 560, a = sp(0.1, L * 0.55);
  const [lx, ly] = xy(-62.6, -67.2, K, cx, cy);
  const hx = mix(cx - 34, lx + 40, a), hy = mix(cy, ly, a);
  return (
    <AbsoluteFill>
      <Snow z={1.3 - 0.12 * (t / L)} />
      <Coast K={K} cx={cx} cy={cy} />
      <Cracks u={interpolate(t, [L * 0.25, L], [0, 0.95], clamp)} />
      <Svg>
        <path d={`M ${cx - 34} ${cy} L ${hx} ${hy}`} stroke={AMBER} strokeWidth={9} strokeDasharray="26 16" />
        <path d="M -34 0 L 8 -22 L 8 22 Z" fill={AMBER} opacity={a > 0.05 ? 1 : 0} transform={`translate(${hx} ${hy}) rotate(${(Math.atan2(cy - ly, cx - lx) * 180) / Math.PI})`} />
        <Dot x={cx} y={cy} t={t} />
      </Svg>
      <Ink text={say} x={lx - 70} align="right" y={ly - 50} size={76} at={Math.max(0.2, cue(w, "land", 0.6) - 0.1)} />
    </AbsoluteFill>
  );
};
const DotAlone: React.FC<G> = ({ say }) => {
  const { t, L } = useS();
  const z = 2 ** interpolate(t, [0, L], [2.2, -4.6], clamp), s = z * 0.9;
  return (
    <AbsoluteFill>
      <Snow z={z * 2} />
      <Svg>
        <g transform={`translate(960 500) scale(${s})`} opacity={interpolate(s, [0.03, 0.09], [0, 1], clamp)}>
          <Boat x={-150} y={0} s={0.8} rot={8} />
          <Boat x={230} y={130} s={0.72} rot={-12} />
          {Array.from({ length: 28 }, (_, i) => <Man key={i} x={(random("cx" + i) - 0.5) * 760} y={(random("cy" + i) - 0.5) * 420} rot={random("cr" + i) * 360} s={0.9} />)}
        </g>
        <g opacity={interpolate(s, [0.05, 0.14], [1, 0], clamp)}><Dot x={960} y={500} t={t} /></g>
      </Svg>
      <Ink text={say} y={850} size={70} at={Math.max(0.3, L - 2)} />
    </AbsoluteFill>
  );
};
export const DotMap: React.FC<G> = (p) => (p.line === "o30" ? <DotLand {...p} /> : <DotAlone {...p} />);

// ---------- o29: the ship goes, the line stays ----------
export const ShipGone: React.FC<G> = ({ say, w }) => {
  const { L, r, sp } = useS();
  const g = Math.max(0.5, Math.min(cue(w, "the ship is gone", 1.2), L - 1.4)), d = sp(g, Math.min(g + 1.5, L - 0.3)), wat = 640;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#E8EDF1,#D3DCE4)" }}>
      <Svg>
        <defs><clipPath id="up"><rect x={0} y={0} width={1920} height={wat} /></clipPath></defs>
        <g clipPath="url(#up)">
          <g transform={`translate(${960 - 40 * d} ${wat + 560 * d}) rotate(${-13 * d})`} fill="none" stroke={INK} strokeWidth={6} strokeLinejoin="round" strokeLinecap="round">
            <path d="M -400 -88 Q -388 10 -340 40 H 300 Q 372 0 420 -104 Q 200 -62 0 -60 Q -220 -60 -400 -88 Z" fill={INK} />
            <path d="M 420 -104 L 545 -146" />
            {[-250, 0, 240].map((x, i) => {
              const h = [330, 420, 440][i];
              return (
                <g key={x}>
                  <path d={`M ${x} -66 V ${-h}`} strokeWidth={9} />
                  {i === 2 ? [190, 270, 345].map((q) => <path key={q} d={`M ${x - 120 + q / 6} ${-q} H ${x + 120 - q / 6}`} />) : <path d={`M ${x} ${-h * 0.42} L ${x - 130} ${-h * 0.62} M ${x} -120 H ${x - 150}`} />}
                  <path d={`M ${x} ${-h} L ${x - 100} -68 M ${x} ${-h} L ${x + 100} -70`} strokeWidth={2.5} />
                </g>
              );
            })}
            <path d="M 240 -440 L 545 -146 M 0 -420 L 240 -345 M -250 -330 L 0 -300" strokeWidth={2.5} />
            <path d="M -120 -66 V -190 H -78 V -66 Z" fill={INK} />
          </g>
        </g>
        <path d={`M 180 ${wat} H 1740`} stroke={INK} strokeWidth={7} />
      </Svg>
      <div style={{ position: "absolute", left: 0, width: 1920, top: 740, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 82, letterSpacing: 4 }}>
        {say.split(". ").map((x, i) => <span key={x} style={{ display: "inline-block", margin: "0 18px", color: i ? "#A3480A" : INK, ...reveal(r(i ? Math.min(g + 1, L - 1.2) : g + 0.25, 0.35)) }}>{i ? x : x + "."}</span>)}
      </div>
    </AbsoluteFill>
  );
};

// ---------- o25, o31, o33: the rope from above ----------
export const RopeLine: React.FC<G> = ({ line, w }) => {
  const { t, L, sp } = useS();
  const run = line === "o33", hold = line === "o31", first = line === "o25";
  const off = first ? sp(0.05, 0.85) : 1;
  const tremble = hold ? Math.sin(t * 38) * 3.2 * interpolate(t, [0.1, 0.8], [0, 1], clamp) : 0;
  const lean = hold ? sp(L * 0.35, L * 0.95) * 34 : run ? 34 : 0;
  const z = first ? mix(1.0, 1.14, t / L) : hold ? mix(1.3, 1.75, t / L) : mix(1.12, 1.0, t / L);
  const fx = hold ? 850 : 900, fy = hold ? 600 : 560;
  const go = run ? sp(0.1, Math.min(L, cue(w, "shackleton", L) + 0.5)) : 0;
  return (
    <AbsoluteFill>
      <Snow z={z * 1.25} x={(960 - fx) * 0.6} />
      <Svg>
        <g transform={`translate(960 540) scale(${z}) translate(${-fx} ${-fy})`}>
          <Boat x={1590} y={520} s={1.05} />
          <path d="M 1402 528 Q 1330 524 1270 516 L 300 512 Q 200 512 120 522" fill="none" stroke="rgba(42,62,90,0.3)" strokeWidth={8} />
          <path d="M 1402 520 Q 1330 514 1270 505 L 300 500 Q 200 500 120 512" fill="none" stroke="#6B5232" strokeWidth={8} />
          {off > 0 ? <Steps a={[720, 530]} b={[760, 760]} u={off} /> : null}
          {run ? <Steps a={[300, 470]} b={[-120, -60]} u={go} /> : null}
          {[300, 440, 580, 720, 860, 1000, 1140, 1270].map((x, i) => {
            const y = 505 + (i % 2 ? 32 : -32);
            if (i === 3) return <Man key={x} x={mix(720, 760, off)} y={mix(537, 770, off)} rot={mix(180, 200, off)} who="mc" s={1.45} walk={off < 1 ? t : 0} />;
            if (i === 4) return <Man key={x} x={x + tremble * 0.6} y={y + lean + tremble} rot={180 - lean * 1.6} s={1.35} />;
            if (run && i === 0) return <Man key={x} x={mix(300, -120, go)} y={mix(470, -60, go)} rot={232} s={1.35} walk={t * 2} />;
            return <Man key={x} x={x} y={y} rot={180 + (i > 3 ? 0 : interpolate(off, [0.4, 1], [0, -150], clamp))} s={1.35} />;
          })}
        </g>
      </Svg>
    </AbsoluteFill>
  );
};

// ---------- o32, m02: two marks ----------
export const TwoMarks: React.FC<G> = ({ line, say, w }) => {
  const { t, L, sp } = useS();
  const m2 = line === "m02";
  const back = m2 ? Math.min(cue(w, "and he comes back", L * 0.6), L - 1.3) : 0;
  const out = m2 ? sp(0.15, back) : 0, inn = m2 ? sp(back, Math.min(L, back + 1.7)) : 0;
  const x = mix(1130, 2080, out) - 950 * inn, z = m2 ? 1.3 : mix(0.85, 1.3, t / L);
  return (
    <AbsoluteFill>
      <Snow z={z * 1.5} />
      <Svg>
        <g transform={`translate(960 520) scale(${z}) translate(-960 -520)`}>
          {m2 ? <Steps a={[1130, 540]} b={[2080, 540]} u={out} s={1.4} /> : null}
          <Man x={800} y={520} s={2.1} who="mc" />
          <Man x={x} y={520} rot={m2 && inn === 0 && out > 0 ? 0 : 180} s={2.1} walk={m2 ? t * 1.6 : 0} />
          {inn > 0 ? <rect x={x - 66} y={501} width={30} height={38} fill="#FFFDF5" stroke={INK} strokeWidth={3} transform={`rotate(-6 ${x - 50} 520)`} /> : null}
        </g>
      </Svg>
      {say ? <div style={note}>{say[0] + say.slice(1).toLowerCase()}</div> : null}
    </AbsoluteFill>
  );
};

// ---------- m04, m05: the clause ----------
export const Contract: React.FC<G> = ({ line, k, w, say }) => {
  const { t, L, sp, r } = useS();
  const only = line === "m05", second = k === 2 || only, wind = Math.sin(t * 2.4) * 0.7, u = only ? sp(0, 0.7) : 0;
  const row = (s: string, on: number) => (
    <div key={s} style={{ display: "flex", justifyContent: "center", gap: 24, opacity: on }}>
      {s.split(" ").map((x) => {
        const key = only && x === "shore";
        return <span key={x} style={{ display: "inline-block", opacity: only && !key ? 1 - u : 1, color: key ? "#A3480A" : INK, transform: key ? `scale(${1 + 0.55 * u})` : undefined }}>{x}</span>;
      })}
    </div>
  );
  return (
    <AbsoluteFill style={{ background: "#26303B" }}>
      <AbsoluteFill style={{ perspective: 1800 }}>
        <div style={{ position: "absolute", left: 210, top: -120, width: 1500, height: 1320, transform: `scale(${mix(1.02, 1.12, t / L)}) rotateZ(${-1.2 + wind * 0.4}deg) rotateY(${wind * 2.6}deg) rotateX(${wind}deg)`, boxShadow: "0 40px 90px rgba(0,0,0,0.55)", overflow: "hidden", background: "#E9DFC8" }}>
          <Img src={staticFile(B + "photos/paper.jpg")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover" }} />
          <div style={{ opacity: 1 - u }}>
            {[190, 250, 310, 370, 960, 1020, 1080, 1140].map((y, i) => <div key={y} style={{ position: "absolute", left: 170, top: y, width: 1100 - (i % 3) * 130, height: 11, borderRadius: 6, background: "rgba(27,38,50,0.17)", filter: "blur(2px)" }} />)}
          </div>
          <div style={{ position: "absolute", left: 0, width: "100%", top: 440, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 104, lineHeight: 1.14, color: INK }}>
            {row("to perform any duty", (second ? 0.32 : r(cue(w, "to perform", 0.1) - 0.08, 0.3)) * (1 - u))}
            {row("on board,", (second ? 0.32 : r(cue(w, "on board", 0.8) - 0.08, 0.3)) * (1 - u))}
            {row("in the boats", only ? 1 : second ? r(cue(w, "in the boats", 0.1) - 0.08, 0.3) : 0)}
            {row("or on the shore", only ? 1 : second ? r(cue(w, "or on the shore", 0.8) - 0.08, 0.3) : 0)}
          </div>
          <div style={{ position: "absolute", inset: 0, background: `linear-gradient(${100 + wind * 8}deg, rgba(0,0,0,0.16), rgba(255,255,255,0.12) 38%, rgba(0,0,0,0.10) 62%, rgba(255,255,255,0.05))` }} />
        </div>
      </AbsoluteFill>
      {!only && say ? <div style={note}>The contract: our graphic, the real words</div> : null}
    </AbsoluteFill>
  );
};

// ---------- m05, m06: the shore ----------
const ShoreFar: React.FC<G> = ({ say }) => {
  const { L, sp } = useS();
  const p = 8.2 * (1 - sp(0.35, L - 0.5)), z = 2 ** p, K = 1.75 * z;
  return (
    <AbsoluteFill>
      <Snow z={z} />
      {K < 60 ? <Coast K={K} cx={1180} cy={520} /> : null}
      <div style={{ position: "absolute", left: 280, width: 1800, top: 350, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 250, color: "#A3480A", transform: `translateX(${interpolate(p, [6, 8.2], [0, -220], clamp)}px) scale(${Math.max(0.24, Math.min(1, z / 60))})` }}>shore</div>
      <Ink text={say} y={870} size={70} at={Math.max(0.4, L - 1.6)} />
    </AbsoluteFill>
  );
};
const ShoreDrawn: React.FC = () => {
  const { t, L, sp } = useS();
  const d = sp(0.2, Math.min(L, 2.6));
  const path = (s: number) =>
    Array.from({ length: 61 }, (_, i) => {
      const a = (i / 60) * Math.PI * 2 - 1.2, q = s * (1 + 0.13 * Math.sin(a * 3 + 1) + 0.07 * Math.sin(a * 7));
      return `${i ? "L" : "M"}${(960 + Math.cos(a) * 470 * q).toFixed(1)} ${(550 + Math.sin(a) * 300 * q).toFixed(1)}`;
    }).join("") + "Z";
  return (
    <AbsoluteFill>
      <Snow z={mix(3.1, 2.7, t / L)} />
      <Svg>
        <g transform={`translate(960 540) scale(${mix(1.08, 0.96, t / L)}) translate(-960 -540)`}>
          <path d={path(1)} fill={`rgba(222,190,128,${0.42 * d})`} stroke={INK} strokeWidth={8} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - d} strokeLinejoin="round" />
          {[1.1, 1.2, 1.31].map((s, i) => <path key={s} d={path(s)} fill="none" stroke={INK} strokeWidth={4 - i} opacity={(0.55 - i * 0.13) * interpolate(d, [0.55 + i * 0.13, 0.7 + i * 0.1], [0, 1], clamp)} pathLength={1} strokeDasharray="0.03 0.018" strokeDashoffset={-t * 0.012 * (i + 1)} />)}
          <Man x={950} y={540} rot={-20} s={3.6} who="mc" />
        </g>
      </Svg>
    </AbsoluteFill>
  );
};
export const Shore: React.FC<G> = (p) => (p.line === "m05" ? <ShoreFar {...p} /> : <ShoreDrawn />);

// ---------- m14: back nine weeks ----------
const MONTHS = "JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER".split(" ");
export const RewindDate: React.FC<G> = ({ w }) => {
  const { t, L, sp } = useS();
  const a = Math.min(Math.max(0.3, cue(w, "go back", 0.8) - 0.2), L - 1.6), u = sp(a, L - 0.35);
  const day = new Date(Date.UTC(1915, 11, 27) - Math.round(64 * u) * 864e5);
  return (
    <AbsoluteFill>
      <Snow z={mix(1.9, 1.35, t / L)} />
      <Cracks from="mid" u={1 - u} wide={1.4} />
      <div style={{ position: "absolute", left: 0, width: 1920, top: 380, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 190, color: INK, lineHeight: 1, fontVariantNumeric: "lining-nums tabular-nums", textShadow: "0 0 50px #E8EFF5, 0 0 22px #E8EFF5, 0 0 10px #E8EFF5", filter: u > 0.04 && u < 0.96 ? "blur(1.6px)" : undefined }}>
        {day.getUTCDate()} {MONTHS[day.getUTCMonth()]}
        <div style={{ fontFamily: DATA_FONT, fontWeight: 800, fontSize: 84, letterSpacing: 18, marginTop: 22 }}>1915</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- title and the small portrait ----------
export const Title07: React.FC = () => {
  const { t, L } = useS();
  const o = interpolate(t, [0.35, 0.55, Math.min(1.65, L - 0.2), Math.min(1.85, L)], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(5,9,14,0.72), rgba(5,9,14,0) 55%)" }} />
      <div style={{ position: "absolute", left: 90, bottom: 190, fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 150, lineHeight: 1.0, color: "#fff", transform: `scale(${1 + 0.03 * t})`, transformOrigin: "0 100%", textShadow: "0 6px 34px rgba(0,0,0,0.7)" }}>
        The man<br />who said <span style={{ color: "#FFB44A" }}>no</span>
      </div>
    </AbsoluteFill>
  );
};
export const Portrait: React.FC<{ say: string; w: W }> = ({ say, w }) => {
  const { t, L, r } = useS();
  const [a, b] = say.split(" · ");
  const at = Math.max(0.1, cue(w, "harry mcnish", 0.4) - 0.1);
  return (
    <AbsoluteFill style={{ background: "#0C1118" }}>
      <Img src={staticFile(B + "photos/03_group.jpg")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", filter: "blur(16px) brightness(0.42) sepia(0.2)", transform: `scale(${1.15 + 0.05 * (t / L)})` }} />
      <div style={{ position: "absolute", left: 290, top: 190, height: 700, transform: `scale(${mix(0.96, 1.03, t / L)}) rotate(-1.6deg)`, padding: 18, background: "#EFE9DB", boxShadow: "0 30px 80px rgba(0,0,0,0.7)", boxSizing: "border-box" }}>
        <Img src={staticFile(B + "photos/04_mcnish_small.jpg")} style={{ height: "100%", display: "block" }} />
      </div>
      <div style={{ position: "absolute", left: 1075, top: 420 }}>
        <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 104, color: "#fff", ...reveal(r(at, 0.35)) }}>{a.replace("HARRY McNISH", "Harry McNish")}</div>
        <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 46, letterSpacing: 9, marginTop: 14, color: "#FFB44A", ...reveal(r(at + 0.3, 0.35)) }}>{b}</div>
      </div>
    </AbsoluteFill>
  );
};

export const GFX: Record<string, React.FC<G>> = { G_DOT_MAP: DotMap, G_SHIP_GONE: ShipGone, G_ROPE_LINE: RopeLine, G_TWO_MARKS: TwoMarks, G_CONTRACT: Contract, G_SHORE: Shore, G_REWIND_DATE: RewindDate };
