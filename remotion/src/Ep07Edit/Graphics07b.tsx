import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile } from "remotion";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { reveal } from "../Ep04/style";
import coast from "./coast07.json";
import nz from "./nz07.json";
import { AMBER, B, Boat, Coast, cue, Dot, type G, Ink, INK, Man, mix, note, Snow, SOFT, Steps, Svg, useS, xy } from "./Graphics07";

// Episode 07 graphics, second part: maps, the ice, the diary. Same rules as Graphics07: amber is always McNish.
// Map positions are from Shackleton, "South" (1919), noon positions, except where a comment says so.
export const RUST = "#A3480A", SEA = "#0E1D2A", PALE = "#EAF1F7";
const line = (p: number[][]) => p.map((q, i) => `${i ? "L" : "M"}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join("");
export const Dark: React.FC<{ children?: React.ReactNode; warm?: boolean }> = ({ children, warm }) => <AbsoluteFill style={{ background: warm ? "radial-gradient(90% 90% at 50% 45%, #2B2620, #12100E)" : "radial-gradient(90% 90% at 50% 45%, #1B2C3B, #0A131C)" }}>{children}</AbsoluteFill>;
export const Paper: React.FC<{ children?: React.ReactNode; style?: React.CSSProperties; flip?: boolean }> = ({ children, style, flip }) => (
  <div style={{ position: "absolute", overflow: "hidden", background: "#E9DFC8", boxShadow: "0 26px 60px rgba(0,0,0,0.5)", ...style }}>
    <Img src={staticFile(B + "photos/paper.jpg")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", transform: flip ? "scaleX(-1)" : undefined }} />
    {children}
  </div>
);
export const Lines: React.FC<{ rows: number[]; left?: number; width?: number; o?: number; gap?: number; seed?: string }> = ({ rows, left = 130, width = 900, o = 0.2, seed = "l" }) => (
  <>{rows.map((y, i) => <div key={y} style={{ position: "absolute", left, top: y, width: width * (0.86 + 0.14 * random(seed + i)), height: 11, borderRadius: 6, background: `rgba(27,38,50,${o})`, filter: "blur(1.5px)" }} />)}</>
);

// ---------- the polar map: unit = degrees from the pole, 0 degrees of longitude up ----------
export const pol = (lat: number, lon: number): [number, number] => [(90 + lat) * Math.sin((lon * Math.PI) / 180), -(90 + lat) * Math.cos((lon * Math.PI) / 180)];
export type View = { S: number; x: number; y: number };   // S pixels for a degree; the pole sits at x, y
export const on = (v: View, p: [number, number]): [number, number] => [v.x + p[0] * v.S, v.y + p[1] * v.S];
const shape = (list: number[][][]) => list.map((p) => line(p.map((q) => [q[0] * 20, q[1] * 20])) + "Z").join("");
const edge = (list: number[][][]) => list.map((p) => p.map((q, i) => { const o = p[(i + p.length - 1) % p.length], cut = Math.abs(q[0]) < 0.04 && Math.abs(o[0]) < 0.04 && q[1] > -1; return `${i && !cut ? "L" : "M"}${(q[0] * 20).toFixed(1)} ${(q[1] * 20).toFixed(1)}`; }).join("")).join("");
const LAND_E = edge(coast.polar_land as number[][][]), SHELF_E = edge(coast.polar_shelf as number[][][]);
const LAND = shape(coast.polar_land as number[][][]), SHELF = shape(coast.polar_shelf as number[][][]), NZ = shape(nz as number[][][]);
export const Polar: React.FC<{ v: View; dark?: boolean }> = ({ v, dark }) => (
  <Svg>
    <g transform={`translate(${v.x} ${v.y}) scale(${v.S / 20})`}>
      <path d={LAND} fill={dark ? "rgba(0,0,0,0.4)" : "rgba(42,62,90,0.35)"} transform="translate(9 11)" />
      <path d={LAND} fill={dark ? "#33485A" : "#8D9CAA"} /><path d={LAND_E} fill="none" stroke={dark ? "#8FA6B8" : INK} strokeWidth={(3 * 20) / Math.abs(v.S)} strokeLinejoin="round" /><path d={NZ} fill={dark ? "#33485A" : "#8D9CAA"} stroke={dark ? "#8FA6B8" : INK} strokeWidth={(3 * 20) / Math.abs(v.S)} strokeLinejoin="round" />
      <path d={SHELF} fill={dark ? "#4A6173" : "#C3CFDA"} /><path d={SHELF_E} fill="none" stroke={dark ? "#8FA6B8" : SOFT} strokeWidth={(1.5 * 20) / Math.abs(v.S)} />
    </g>
  </Svg>
);
const Draw: React.FC<{ p: [number, number][]; u: number; color: string; w?: number; dash?: string }> = ({ p, u, color, w = 7, dash }) => {
  const id = React.useId();
  const d = line(p);
  return (
    <>
      <defs><mask id={id}><path d={d} fill="none" stroke="#fff" strokeWidth={w * 3} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - u} /></mask></defs>
      {u > 0 ? <path d={d} fill="none" stroke={color} strokeWidth={w} strokeLinejoin="round" strokeLinecap={dash ? "butt" : "round"} strokeDasharray={dash} mask={`url(#${id})`} /> : null}
    </>
  );
};

// ---------- t02: the plan and the drift ----------
const IN: [number, number][] = [[-54.28, -36.5], [-58.45, -22.1], [-58.47, -20.5], [-59.77, -18.4], [-61.5, -18.2], [-64.5, -17.3], [-66.8, -15.9], [-69.8, -15.7], [-70.5, -20.3], [-72.03, -16.1], [-73.2, -20.7], [-74.15, -27.3], [-76.45, -28.9], [-76.57, -31.5]];
const DRIFT: [number, number][] = [[-76.57, -31.5], [-76.82, -33.9], [-76.95, -35.1], [-76.9, -36.2], [-76.98, -37.8], [-75.38, -42.2], [-72.43, -48.2], [-71.38, -49.2], [-69.5, -51], [-69.23, -51.1], [-69.35, -50.6], [-69.08, -51.5]];
// the way he hoped to go: Weddell coast, the pole, McMurdo Sound. Drawn as two straight lines; he never walked it
const PLAN: [number, number][] = [[-77.9, -34.6], [-90, 0], [-77.8, 166.7]];
export const Drift: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const a = cue(w, "but his ship", 1.2), b = cue(w, "nine months", 3), z = sp(a, a + 1.4);
  const v: View = { S: mix(19, 46, z), x: mix(1040, 1290, z), y: mix(590, 1160, z) };
  const at = (q: [number, number]) => on(v, pol(q[0], q[1]));
  const d = sp(a + 0.2, b + 0.5), i = d * (DRIFT.length - 1), k = Math.min(DRIFT.length - 2, Math.floor(i));
  const p0 = at(DRIFT[k]), p1 = at(DRIFT[k + 1]), s: [number, number] = [mix(p0[0], p1[0], i - k), mix(p0[1], p1[1], i - k)];
  const pole = at([-90, 0]), mid = at([-72.4, -48]);
  return (
    <AbsoluteFill>
      <Snow z={mix(1.2, 2.2, z)} />
      <Polar v={v} />
      <Svg>
        <Draw p={IN.map(at)} u={sp(0, 0.7)} color={INK} w={6} />
        <Draw p={PLAN.map(at)} u={sp(0.1, 1.1)} color={INK} w={6} dash="18 14" />
        <Draw p={DRIFT.map(at)} u={d} color={RUST} w={13} />
        <Dot x={s[0]} y={s[1]} t={t} />
      </Svg>
      <div style={{ opacity: 1 - z }}><Ink text="THE PLAN" x={pole[0] + 40} y={pole[1] - 74} align="left" size={62} at={0.25} /></div>
      <div style={{ position: "absolute", left: mid[0] - 290, top: mid[1] - 250, width: 500, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 66, letterSpacing: 3, color: RUST, textShadow: "0 0 22px #E8EFF5, 0 0 9px #E8EFF5", ...reveal(r(a + 0.9, 0.4)) }}>THE DRIFT<div style={{ color: INK, fontSize: 46, marginTop: 6, ...reveal(r(Math.min(b - 0.1, L - 1), 0.3)) }}>9 MONTHS</div></div>
    </AbsoluteFill>
  );
};

// ---------- t06, m08: two things said about him ----------
const Strip: React.FC<{ text: string; x: number; y: number; rot: number; size: number; width: number; s?: number; flip?: boolean }> = ({ text, x, y, rot, size, width, s = 1, flip }) => (
  <Paper flip={flip} style={{ left: x, top: y, width, height: size * 2.1, transform: `rotate(${rot}deg) scale(${s})`, clipPath: "polygon(0 3%, 12% 0, 31% 4%, 55% 1%, 78% 5%, 100% 1%, 99% 96%, 81% 100%, 60% 96%, 37% 100%, 15% 96%, 1% 100%)" }}>
    <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: size, color: INK, whiteSpace: "nowrap" }}>{text}</div>
  </Paper>
);
export const Quote: React.FC<G> = ({ line: id, w }) => {
  const { t, L, sp } = useS();
  if (id === "m08") {
    const a = cue(w, "grossly", 2.3), b = cue(w, "insubordinate", 3), word = (s: string, at: number, size: number) => { const u = sp(at - 0.1, at + 0.12); return <div style={{ opacity: u, transform: `scale(${mix(1.5, 1, u)})`, fontSize: size }}>{s}</div>; };
    return (
      <Dark>
        <Paper style={{ left: 250, top: 190, width: 1420, height: 700, transform: `rotate(-1deg) scale(${mix(0.97, 1.05, t / L)})` }}>
          <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", lineHeight: 1.05, fontFamily: DISPLAY_FONT, fontWeight: 900, color: INK }}>{word("“grossly", a, 150)}{word("insubordinate”", b, 162)}</div>
          <div style={{ position: "absolute", left: 0, width: "100%", bottom: 46, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: 36, letterSpacing: 3, color: SOFT }}>THOMAS ORDE-LEES</div>
        </Paper>
      </Dark>
    );
  }
  const a = cue(w, "a perfect pig", 4.1), hit = sp(a - 0.3, a + 0.15), shake = t > a + 0.1 ? Math.sin((t - a) * 40) * 7 * Math.exp(-(t - a) * 5) : 0;
  return (
    <Dark warm>
      <AbsoluteFill style={{ transform: `translateX(${shake}px) scale(${mix(1, 1.05, t / L)})` }}>
        <Strip text="“like a trojan”" x={480} y={mix(390, 210, hit)} width={960} size={118} rot={mix(-1.5, -9, hit)} />
        <div style={{ opacity: interpolate(t, [a - 0.3, a - 0.18], [0, 1], clamp) }}><Strip flip text="“a perfect pig in every way”" x={260} y={mix(1100, 520, hit)} width={1400} size={100} rot={mix(9, 2, hit)} /></div>
      </AbsoluteFill>
      <div style={note}>Both by Thomas Orde-Lees</div>
    </Dark>
  );
};

// ---------- c03: the food ----------
export const Food: React.FC<G> = () => {
  const { t, L } = useS();
  return (
    <Dark warm>
      <Svg>
        <g transform={`translate(960 540) scale(${mix(1, 1.07, t / L)}) translate(-960 -540)`}>
          <rect x={0} y={742} width={1920} height={60} fill="#5A4632" /><rect x={0} y={742} width={1920} height={8} fill="#7D6346" />
          {Array.from({ length: 7 }, (_, i) => {
            const o = interpolate(t, [L * (0.16 + (6 - i) * 0.115), L * (0.16 + (6 - i) * 0.115) + 0.14], [1, i < 2 ? 1 : 0.1], clamp), x = 150 + i * 236;
            return (
              <g key={i} opacity={o}>
                <ellipse cx={x + 106} cy={744} rx={104} ry={13} fill="rgba(0,0,0,0.5)" />
                <rect x={x} y={500} width={196} height={242} rx={9} fill="#9AA5AC" /><rect x={x + 18} y={500} width={34} height={242} fill="#C9D2D8" opacity={0.7} /><rect x={x + 150} y={500} width={46} height={242} fill="#5D686F" opacity={0.7} />
                <rect x={x} y={552} width={196} height={138} fill="#D9C79F" /><rect x={x + 34} y={592} width={128} height={11} fill="#7B6747" /><rect x={x + 52} y={624} width={92} height={11} fill="#7B6747" opacity={0.6} />
                <ellipse cx={x + 98} cy={500} rx={98} ry={17} fill="#B9C3C9" stroke="#59646B" strokeWidth={4} />
              </g>
            );
          })}
        </g>
      </Svg>
    </Dark>
  );
};

// ---------- c07, w08: two dates ----------
export const TwoLines: React.FC<G> = ({ line: id, w }) => {
  const { t, L, sp, r } = useS();
  const late = id === "w08", a = late ? 0 : cue(w, "fifteen years later", 1.9), b = late ? 0.2 : cue(w, "a visitor", 3.4), fold = late ? 0 : sp(a - 0.5, a + 0.3), run = late ? 1 : sp(a, b);
  const c = cue(w, "we cannot know", 5), dim = late ? sp(c - 0.1, c + 0.5) : 0, g = late ? sp(0.8, 2.6) : 0;
  const date = (s: string, x: number, o: number) => <div style={{ position: "absolute", left: x, width: 700, top: 210, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 130, color: INK, fontVariantNumeric: "lining-nums", textShadow: "0 0 30px #E8EFF5", ...reveal(o) }}>{s}</div>;
  const card = (x: number, children: React.ReactNode, f = 0) => (
    <div style={{ position: "absolute", left: x, top: 470, width: 700, height: 360, perspective: 1400 }}>
      <Paper style={{ inset: 0, transformOrigin: "50% 0", transform: `rotateX(${-f * 84}deg)` }}><div style={{ position: "absolute", inset: 40, display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 60, lineHeight: 1.2, color: INK }}>{children}</div></Paper>
    </div>
  );
  return (
    <AbsoluteFill>
      <Snow z={mix(1.3, 1.55, t / L)} />
      <AbsoluteFill style={{ opacity: 1 - dim * 0.45 }}>
        <Svg>
          <path d={`M 510 410 H ${mix(510, 1410, run)}`} stroke={INK} strokeWidth={6} />
          {Array.from({ length: 16 }, (_, i) => (i / 15 <= run ? <path key={i} d={`M ${510 + i * 60} ${i % 15 ? 396 : 380} V ${i % 15 ? 424 : 440}`} stroke={i % 15 ? SOFT : INK} strokeWidth={i % 15 ? 5 : 8} /> : null))}
          {late ? Array.from({ length: 15 }, (_, i) => { const h = (i + 1) * 4.2 * interpolate(g * 15, [i, i + 1], [0, 1], clamp); return <rect key={i} x={518 + i * 60} y={410 - h / 2} width={44} height={h} fill={RUST} opacity={0.75} />; }) : null}
        </Svg>
        {date("1915", 160, late ? 1 : r(0, 0.25))}{date("1930", 1060, late ? 1 : r(b - 0.3, 0.4))}
        {card(160, "“I knew it was impossible to take her with us”", fold)}
        {late || t > b - 0.3 ? <div style={{ opacity: late ? 1 : r(b - 0.2, 0.4) }}>{card(1060, late ? "“Shackleton killed my cat.”" : <span style={{ fontSize: 190, color: RUST, ...reveal(r(cue(w, "something very different", 4.5), 0.4)) }}>?</span>)}</div> : null}
      </AbsoluteFill>
      {late ? <div style={{ position: "absolute", left: 0, width: 1920, top: 880, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 130, color: RUST, lineHeight: 1, ...reveal(r(c - 0.05, 0.4)) }}>?</div> : null}
    </AbsoluteFill>
  );
};

// ---------- b01: the ship he wanted to build ----------
export const NewShip: React.FC<G> = ({ w }) => {
  const { t, L, sp } = useS();
  const no = cue(w, "has said no", 3), u = sp(0, 2.1), e = sp(no + 0.25, Math.min(L, no + 1.4));
  const S = ["M 430 640 Q 480 760 620 780 H 1260 Q 1420 770 1500 610 Q 1200 680 900 676 Q 620 674 430 640 Z", "M 480 700 Q 900 740 1450 690", "M 860 676 V 150", "M 860 190 L 1240 600 L 870 620 Z", "M 850 210 L 600 610 L 850 616 Z", "M 1500 610 L 1640 560 L 860 170", "M 560 740 V 690 M 700 760 V 684 M 860 770 V 690 M 1020 768 V 690 M 1180 764 V 686 M 1330 744 V 680"];
  return (
    <AbsoluteFill>
      <Snow z={1.6} />
      <Svg>
        <g transform={`translate(960 560) scale(${mix(1, 1.07, t / L)}) translate(-960 -560)`}>
          <path d={S[0]} fill="#E9E4D8" opacity={0.55 * u * (1 - e)} />
          <defs><mask id="rub7" maskUnits="userSpaceOnUse" x={0} y={0} width={1920} height={1080}><rect width={1920} height={1080} fill="#fff" />{e > 0 ? <path d="M 700 150 L 1100 130 L 380 300 L 1680 200 L 420 440 L 1680 380 L 380 590 L 1680 540 L 400 720 L 1620 760" fill="none" stroke="#1a1a1a" strokeWidth={190} strokeLinejoin="round" strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - e} /> : null}</mask></defs>
          <g mask="url(#rub7)">{S.map((d, i) => <path key={d} d={d} fill="none" stroke={INK} strokeWidth={i === 2 ? 11 : 7} strokeLinejoin="round" strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - interpolate(u, [i * 0.09, i * 0.09 + 0.44], [0, 1], clamp)} />)}</g>
          {Array.from({ length: 15 }, (_, i) => { const x = 200 + i * 108 + random("a" + i) * 50, q = (random("b" + i) - 0.5) * 70, l = 220 + random("c" + i) * 260; return <g key={i} transform={`translate(${x} ${880 + random("d" + i) * 70}) rotate(${q})`}><rect x={-l / 2 + 12} y={4} width={l} height={28} fill="rgba(42,62,90,0.35)" /><rect x={-l / 2} y={-14} width={l} height={28} fill={["#6E5B45", "#8A7152", "#4F4132"][i % 3]} stroke={INK} strokeWidth={4} /></g>; })}
        </g>
      </Svg>
    </AbsoluteFill>
  );
};

// ---------- b03: four tools ----------
const wood = "#A97C48", steel = "#AEB9C1";
const TOOL: React.ReactNode[] = [
  <g key="s" stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d={`M -60 -230 L 62 -230 L 30 190 L ${Array.from({ length: 21 }, (_, i) => `${-60 + (i % 2 ? 0 : 16)} ${190 - i * 20}`).join(" L ")} Z`} fill={steel} /><path d="M -62 182 H 56 Q 78 300 20 326 H -36 Q -92 300 -62 182 Z M -22 222 Q -40 280 -6 288 Q 32 282 20 222 Z" fill={wood} fillRule="evenodd" /></g>,
  <g key="h" stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d="M -19 -170 H 19 L 26 320 H -26 Z" fill={wood} /><path d="M -112 -226 H -52 Q -20 -236 34 -226 Q 88 -232 124 -190 Q 70 -196 40 -160 H -52 Q -70 -170 -112 -164 Z" fill="#59656E" /></g>,
  <g key="c" stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d="M -36 -250 L 36 -222 V 40 H -36 Z" fill={steel} /><path d="M -24 40 H 24 L 20 84 H -20 Z" fill="#59656E" /><path d="M -32 84 H 32 Q 46 200 34 308 H -34 Q -46 200 -32 84 Z" fill={wood} /></g>,
  <g key="a" stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d="M -10 -190 Q 54 20 14 320 H -32 Q 2 40 -50 -180 Z" fill={wood} /><path d="M 44 -236 L -84 -226 Q -152 -190 -172 -78 L -146 -76 Q -116 -164 -58 -168 L 44 -174 Z" fill={steel} /></g>,
];
export const Tools: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const at = [cue(w, "saw", 1.4), cue(w, "hammer", 2.2), cue(w, "chisel", 3.1), cue(w, "adze", 3.9)], axe = cue(w, "which is", 4.6), f = sp(axe - 0.1, axe + 0.7);
  return (
    <AbsoluteFill style={{ background: "#3A2C1F", overflow: "hidden" }}>
      <AbsoluteFill style={{ transformOrigin: "84% 42%", transform: `scale(${mix(1, 1.05, t / L) + 0.24 * f})` }}>
        <Svg>
          {[0, 1, 2, 3].map((i) => <g key={i}><rect x={-60} y={i * 280 - 20} width={2040} height={272} fill={["#8A6B49", "#7E6142", "#927350", "#846647"][i]} />{Array.from({ length: 7 }, (_, j) => <path key={j} d={`M -60 ${i * 280 + 12 + j * 34} Q ${500 + random(`g${i}${j}`) * 700} ${i * 280 + 12 + j * 34 + (random(`h${i}${j}`) - 0.5) * 46} 1980 ${i * 280 + 12 + j * 34}`} stroke="#4E3A26" strokeWidth={2 + random(`k${i}${j}`) * 3} opacity={0.34} fill="none" />)}</g>)}
          {TOOL.map((x, i) => {
            const u = interpolate(t, [at[i] - 0.22, at[i] + 0.04], [0, 1], clamp), b = t > at[i] ? Math.sin((t - at[i]) * 30) * 5 * Math.exp(-(t - at[i]) * 9) : 0, px = 300 + i * 440;
            return u > 0 ? <g key={i} opacity={Math.min(1, u * 2) * (i < 3 ? 1 - 0.6 * f : 1)}><g transform={`translate(${px + mix(90, 20, u)} ${mix(560, 482, u)}) rotate(${[5, -4, 3, -3][i] + b}) scale(${mix(1.7, 1.06, u)})`} opacity={0.38} style={{ filter: "brightness(0) blur(7px)" }}>{x}</g><g transform={`translate(${px} ${mix(380, 460, u)}) rotate(${[5, -4, 3, -3][i] + b}) scale(${mix(1.7, 1.06, u)})`}>{x}</g></g> : null;
          })}
        </Svg>
        {["SAW", "HAMMER", "CHISEL", "ADZE"].map((s, i) => <div key={s} style={{ position: "absolute", left: 300 + i * 440 - 200, width: 400, top: 850, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 60, letterSpacing: 4, color: "#fff", textShadow: "0 3px 16px #000, 0 0 6px #000", ...reveal(r(at[i], 0.25) * (i < 3 ? 1 - 0.6 * f : 1)) }}>{s}</div>)}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- pieces of ice: a jittered grid; gap(x, y) = how far each piece has shrunk, 0..1 ----------
const Plates: React.FC<{ gap: (x: number, y: number) => number; n?: number; seed?: string; turn?: number }> = ({ gap, n = 13, seed = "p", turn = 0 }) => {
  const c = 1920 / (n - 1), m = Math.ceil(1080 / c) + 2;
  const P = (i: number, j: number): [number, number] => [(i - 0.5 + (random(`${seed}x${i}_${j}`) - 0.5) * 0.74) * c, (j - 0.5 + (random(`${seed}y${i}_${j}`) - 0.5) * 0.74) * c];
  return (
    <>{Array.from({ length: (n + 1) * m }, (_, q) => {
      const i = q % (n + 1), j = Math.floor(q / (n + 1)), p = [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], x = (p[0][0] + p[2][0]) / 2, y = (p[0][1] + p[2][1]) / 2, g = gap(x, y);
      if (g >= 1) return null;
      const s = 1.006 - 0.5 * g;
      return <g key={q} transform={`translate(${x} ${y}) rotate(${(random(`${seed}r${q}`) - 0.5) * 50 * g + turn * g}) scale(${s})`}><path d={line(p.map((v) => [v[0] - x + 7, v[1] - y + 10])) + "Z"} fill="rgba(4,14,24,0.55)" opacity={g > 0.02 ? 1 : 0} /><path d={line(p.map((v) => [v[0] - x, v[1] - y])) + "Z"} fill={g > 0.02 ? "#DCE5EC" : "#DDE5EC"} stroke={g > 0.02 ? "#AEBFCC" : "#DDE5EC"} strokeWidth={g > 0.02 ? 5 : 2} strokeLinejoin="round" /></g>;
    })}</>
  );
};

// ---------- f01, f03, f05: the march ----------
const Arrow: React.FC<{ x0: number; x1: number; y: number; color?: string; w?: number }> = ({ x0, x1, y, color = INK, w = 12 }) => <><path d={`M ${x0} ${y} H ${x1 + 20}`} stroke={color} strokeWidth={w} strokeDasharray="34 18" /><path d="M -46 0 L 12 -32 L 12 32 Z" fill={color} transform={`translate(${x1} ${y})`} /></>;
export const March: React.FC<G> = ({ line: id, w }) => {
  const { t, L, sp } = useS();
  if (id === "f01") {
    const a = cue(w, "to march west", 1.1), u = sp(a - 0.2, L - 0.5), K = mix(1.75, 1.85, t / L), cx = 1340, cy = 560, [lx] = xy(-62, -67.1, K, cx, cy);
    return <AbsoluteFill><Snow z={1.25} /><Coast K={K} cx={cx} cy={cy} /><Svg>{u > 0 ? <Arrow x0={cx - 36} x1={mix(cx - 60, lx + 70, u)} y={cy} /> : null}<Dot x={cx} y={cy} t={t} /></Svg><Ink text="LAND" x={lx - 60} align="right" y={cy - 50} size={80} at={cue(w, "towards land", 2.1)} /></AbsoluteFill>;
  }
  if (id === "f03") {
    const a = cue(w, "stops anyway", 0.9), b = cue(w, "too broken", 3), u = sp(0, a + 0.1), k = sp(a - 0.1, b + 0.6), x1 = mix(1420, 1120, u);
    return (
      <AbsoluteFill style={{ background: "#12283A" }}>
        <AbsoluteFill style={{ transform: `scale(${mix(1.06, 1.0, t / L)})` }}>
          <Snow z={1.5} />
          <svg viewBox="0 0 1920 1080" style={{ position: "absolute", width: 1920, height: 1080 }}>
            <defs><linearGradient id="wet"><stop offset="0" stopColor="#12283A" /><stop offset="0.82" stopColor="#12283A" /><stop offset="1" stopColor="#12283A" stopOpacity={0} /></linearGradient></defs>
            <rect width={1160} height={1080} fill="url(#wet)" opacity={interpolate(k, [0, 0.15], [0, 1], clamp)} />
            {k > 0 ? <Plates gap={(x) => (x > 1060 ? 1 : Math.min(0.9, k * (0.24 + 0.5 * interpolate(x, [0, 1060], [1, 0.1], clamp))))} turn={10 * t} /> : null}
            {[0, 1, 2].map((i) => <Man key={i} x={x1 + 130 + i * 56} y={520 + (i % 2) * 40} rot={180} s={1.4} walk={u < 1 ? t : 0} />)}
            <Boat x={x1 + 520} y={540} s={1.05} rot={180} />
            <path d={`M ${x1 + 300} 540 H ${x1 + 340}`} stroke="#6B5232" strokeWidth={7} />
          </svg>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  // f05: the line is 12 km at the scale of the map it sits on. Its bends are drawn; the book gives only the distance
  const a = cue(w, "about twelve", 2), b = cue(w, "at that speed", 3.9), u = sp(0.2, a + 0.9), o = sp(b - 0.1, Math.min(L, b + 1.6)), km = Math.round(12 * u), K = 2 ** mix(Math.log2(62), Math.log2(1.9), o), cx = mix(1330, 1330, o), cy = 540;
  const Q = [[0, 0], [-1.6, 0.5], [-3.1, -0.4], [-4.3, 0.9], [-6.2, 0.7], [-7.4, -0.5], [-9.3, -0.1], [-10.4, 1.0], [-11.8, 0.6]].map((q): [number, number] => [cx + q[0] * K, cy + q[1] * K]);
  const [lx] = xy(-62, -67.1, K, cx, cy);
  return (
    <AbsoluteFill>
      <Snow z={K / 30} />
      {K < 30 ? <Coast K={K} cx={cx} cy={cy} /> : null}
      <Svg><Draw p={Q} u={u} color={RUST} w={Math.max(6, 11 * (1 - o))} /><circle cx={cx} cy={cy} r={12} fill={INK} /></Svg>
      <div style={{ position: "absolute", left: mix(520, 1120, o), top: mix(660, 590, o), fontFamily: DATA_FONT, fontWeight: 800, fontSize: mix(150, 84, o), letterSpacing: 2, color: RUST, fontVariantNumeric: "tabular-nums", whiteSpace: "nowrap", textShadow: "0 0 26px #E8EFF5, 0 0 10px #E8EFF5" }}>{t > a - 0.1 && km > 11 ? "about 12 km" : `${km} km`}</div>
      <div style={{ opacity: interpolate(o, [0.75, 0.95], [0, 1], clamp) }}><Ink text="LAND" x={lx - 60} align="right" y={cy - 50} size={80} at={0} /></div>
    </AbsoluteFill>
  );
};

// ---------- f02: three times over the same ice ----------
export const ThreeTimes: React.FC<G> = ({ w, say }) => {
  const { t, L, sp } = useS();
  const b = cue(w, "then walk back", 2.7), c = cue(w, "for the other", 3.5), A = sp(0.2, b), R = sp(b, c + 0.1), C = sp(c + 0.1, L - 0.6);
  const ax = mix(260, 1010, A), cx = mix(260, 1010, C), y1 = 350, y2 = 700;
  const gang = (x: number, y: number, rot: number, walk: number, n = 18) => Array.from({ length: n }, (_, i) => <Man key={i} x={x + Math.floor(i / 2) * 50} y={y + (i % 2 ? 30 : -30) + (random("g" + i) - 0.5) * 10} rot={rot} s={1.12} walk={walk} />);
  const lane = (u: number, y: number, back?: boolean) => <Steps a={back ? [1480, y] : [420, y]} b={back ? [420, y] : [1480, y]} u={u} s={1.5} />;
  return (
    <AbsoluteFill>
      <Snow z={mix(1.45, 1.3, t / L)} />
      <Svg>
        <g transform={`translate(960 540) scale(${mix(1.04, 0.98, t / L)}) translate(-960 -540)`}>
          {[[A, y1], [C, y2]].map(([u, y]) => <path key={y} d={`M 330 ${y} H ${mix(330, 960, u)}`} stroke="rgba(42,62,90,0.26)" strokeWidth={44} />)}
          {lane(A, y1)}{lane(R, 525, true)}{lane(C, y2)}
          <Boat x={ax} y={y1} s={0.86} /><Boat x={cx} y={y2} s={0.8} />
          {A < 1 ? <><path d={`M ${ax + 150} ${y1} H ${ax + 590}`} stroke="#6B5232" strokeWidth={6} />{gang(ax + 200, y1, 0, t)}</> : R < 1 ? gang(mix(1210, 460, R), mix(y1, y2, R), 180, t * 1.6) : <><path d={`M ${cx + 145} ${y2} H ${cx + 590}`} stroke="#6B5232" strokeWidth={6} />{gang(cx + 200, y2, 0, t)}</>}
          {[[A, y1, "1"], [R, 525, "2"], [C, y2, "3"]].map(([u, y, n]) => <text key={n} x={120} y={(y as number) + 34} fontFamily={DATA_FONT} fontWeight={800} fontSize={100} fill={RUST} textAnchor="middle" opacity={(u as number) > 0.02 ? 1 : 0}>{n}</text>)}
        </g>
      </Svg>
      <Ink text={say} y={890} size={64} at={cue(w, "they sink", 4.5)} />
    </AbsoluteFill>
  );
};

// ---------- f05: food and the way to land, to scale ----------
export const Days: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const a = cue(w, "more than three hundred", 1.1), b = cue(w, "they had food", 3.5), px = 7, u = sp(a - 0.3, a + 1.3), f = sp(b - 0.1, b + 0.7);
  const label = (s: string, n: string, y: number, o: number, c: string) => <div style={{ position: "absolute", left: 160, top: y, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 62, letterSpacing: 3, color: INK, textShadow: "0 0 20px #E8EFF5", ...reveal(o) }}>{s} <span style={{ color: c, fontSize: 84, marginLeft: 18 }}>{n}</span></div>;
  return (
    <AbsoluteFill>
      <Snow z={mix(1.2, 1.35, t / L)} />
      <Svg>
        <rect x={160} y={350} width={300 * px * u} height={120} fill={INK} />
        {Array.from({ length: 10 }, (_, i) => (i * 30 * px < 300 * px * u ? <path key={i} d={`M ${160 + i * 30 * px} 350 V 470`} stroke="#DDE5EC" strokeWidth={3} opacity={0.5} /> : null))}
        <rect x={160} y={720} width={42 * px * f} height={120} fill={RUST} />
      </Svg>
      {label("TO REACH LAND", "300+ DAYS", 222, r(Math.max(0, a - 0.5), 0.3), INK)}{label("FOOD", "42 DAYS", 592, r(b, 0.3), RUST)}
    </AbsoluteFill>
  );
};

// ---------- m09, l11, d06: what is not on the page ----------
const PageHead: React.FC<{ s: string }> = ({ s }) => <div style={{ position: "absolute", left: 0, width: "100%", top: 62, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 48, letterSpacing: 8, color: INK }}>{s}</div>;
export const Nothing: React.FC<G> = ({ line: id, w }) => {
  const { t, L, sp, r } = useS();
  const page = (children: React.ReactNode, z = 1, y = 0) => <AbsoluteFill style={{ transform: `translateY(${y}px) scale(${z})` }}><Paper style={{ left: 360, top: 60, width: 1200, height: 1180 }}>{children}</Paper></AbsoluteFill>;
  if (id === "m09") {
    const a = cue(w, "left the refusal out", 1.8), u = sp(0.1, 0.9), g = r(a - 0.1, 0.4);
    return (
      <Dark warm>
        {page(<><PageHead s="SOUTH" /><Lines rows={[190, 240, 290, 340, 390]} width={940} /><Lines rows={[760, 810, 860, 910, 960, 1010, 1060]} width={940} seed="m" /><div style={{ position: "absolute", left: 110, top: 460, width: 980, height: 240, border: `5px dashed ${RUST}`, borderRadius: 8, opacity: g, background: "rgba(255,255,255,0.35)" }} /></>, mix(1, 1.07, t / L))}
        {u < 1 ? <div style={{ position: "absolute", inset: 0, perspective: 2200 }}><Paper style={{ left: 360, top: 60, width: 1200, height: 1180, transformOrigin: "0 50%", transform: `rotateY(${-u * 110}deg)`, opacity: Math.max(0, Math.min(1, (0.88 - u) / 0.26)) }}><PageHead s="SOUTH" /><Lines rows={[190, 240, 290, 340, 390, 440, 490, 540, 590, 640, 690, 740, 790, 840, 890, 940]} width={940} seed="n" /></Paper></div> : null}
        <div style={note}>Shackleton's book, 1919: our drawing</div>
      </Dark>
    );
  }
  if (id === "l11") {
    const a = cue(w, "he did not say", 3.3), b = cue(w, "timothy mccarthy", 7), c = cue(w, "to look after", 9), strike = sp(a + 0.45, a + 0.95);
    const T: React.CSSProperties = { position: "absolute", left: 110, width: 980, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, color: INK };
    return (
      <Dark warm>
        {page(
          <>
            <PageHead s="SOUTH" /><Lines rows={[170, 212]} width={940} />
            <div style={{ ...T, top: 300, fontSize: 84, opacity: r(a, 0.5) * mix(1, 0.3, strike) }}><span style={{ position: "relative" }}>McNish in charge<span style={{ position: "absolute", left: -12, top: "54%", height: 9, width: `${strike * 106}%`, background: RUST }} /></span></div>
            <div style={{ ...T, top: 424, fontSize: 40, fontFamily: DATA_FONT, fontWeight: 800, letterSpacing: 4, color: RUST, ...reveal(r(a + 0.1, 0.3)) }}>NOT IN THE BOOK</div>
            <div style={{ ...T, top: 570, fontSize: 92, ...reveal(r(b - 0.1, 0.4)) }}>Timothy McCarthy</div>
            <div style={{ ...T, top: 700, fontSize: 56, ...reveal(r(c - 0.1, 0.4)) }}>to look after McNish and Vincent</div>
            <Lines rows={[850, 892, 934, 976, 1018]} width={940} seed="q" />
          </>, mix(1, 1.06, t / L), -30)}
        <div style={{ ...note, left: "auto", right: 60 }}>Our drawing, not a copy of the page</div>
      </Dark>
    );
  }
  const a = cue(w, "we looked", 1.3), b = cue(w, "we did not find", 4.4), n = 12, q = interpolate(t, [a, b], [0, n], { ...clamp, easing: (x) => x * x });
  return (
    <Dark warm>
      {page(null, mix(1, 1.05, t / L))}
      <div style={{ position: "absolute", inset: 0, perspective: 2200, transform: `scale(${mix(1, 1.05, t / L)})` }}>
        {[1, 0].map((k) => { const i = Math.floor(q) + k, u = k ? 0 : q % 1; return i >= n ? null : <Paper key={i} flip={i % 2 === 1} style={{ left: 360, top: 60, width: 1200, height: 1180, transformOrigin: "0 50%", transform: `rotateY(${-u * 118}deg)`, opacity: Math.max(0, Math.min(1, (0.84 - u) / 0.26)) }}>{i ? <Lines rows={Array.from({ length: 18 }, (_, j) => 130 + j * 50)} width={940} seed={"z" + i} /> : null}</Paper>; })}
      </div>
      <div style={{ position: "absolute", left: 360, width: 1200, top: 360, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 230, color: RUST, opacity: t < a ? r(0, 0.2) : t > b ? r(b + 0.5, 0.5) : 0 }}>{t < a ? "Why?" : "?"}</div>
    </Dark>
  );
};

// ---------- m09, f08, f09, f10: one line in a diary, printed two ways ----------
const Door: React.FC<{ x: number; open: number; word: string; o: number; lit: number }> = ({ x, open, word, o, lit }) => (
  <div style={{ position: "absolute", left: x, top: 130, width: 560, height: 860, opacity: o }}>
    <div style={{ position: "absolute", left: 0, width: 560, top: 0, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 130, color: lit ? "#F6D9A8" : "#AEBAC4" }}>{word}</div>
    <div style={{ position: "absolute", left: 120, top: 220, width: 320, height: 600, background: "linear-gradient(180deg,#FFE9BE,#E7A850)", boxShadow: `0 0 ${140 * open}px rgba(246,190,100,${0.75 * open})`, border: "16px solid #3A2C20", perspective: 1100 }}>
      <div style={{ position: "absolute", inset: 0, transformOrigin: "0 50%", transform: `rotateY(${-open * 74}deg)`, background: "linear-gradient(90deg,#54402D,#6C5339)" }}>
        {[60, 320].map((y) => <div key={y} style={{ position: "absolute", left: 44, right: 44, top: y, height: 200, border: "7px solid #3F2F21" }} />)}
        <div style={{ position: "absolute", right: 16, top: 276, width: 22, height: 22, borderRadius: 11, background: "#D2B071" }} />
      </div>
    </div>
  </div>
);
export const Forgive: React.FC<G> = ({ line: id, w }) => {
  const { t, L, sp, r } = useS();
  if (id === "f10") {
    const a = cue(w, "but one of those", 2), c = cue(w, "a door closing", 3.1), d = cue(w, "the other", 4.5), blur = 1;
    return (
      <Dark warm>
        <AbsoluteFill style={{ opacity: 1 - sp(a - 0.45, a + 0.1) }}><Paper style={{ left: 410, top: 170, width: 1100, height: 1000, transform: "rotate(-2deg)" }}><div style={{ filter: "blur(9px)", opacity: blur }}><Lines rows={Array.from({ length: 11 }, (_, i) => 120 + i * 72)} width={840} o={0.5} seed="d" /></div></Paper></AbsoluteFill>
        {t < a + 0.3 ? <div style={{ ...note, opacity: 1 - r(a - 0.2, 0.3) }}>We have not seen the page</div> : null}
        <AbsoluteFill style={{ transform: `scale(${mix(0.97, 1.04, t / L)})` }}><Door x={330} word="forgive" open={0.9 * (1 - sp(c, c + 0.9))} o={r(a - 0.1, 0.5)} lit={t < c + 0.5 ? 1 : 0} /><Door x={1030} word="forget" open={0.52 + 0.06 * Math.sin(t * 1.6)} o={r(a - 0.1, 0.5) * (t < d - 0.2 ? 0.55 : mix(0.55, 1, r(d - 0.2, 0.4)))} lit={1} /></AbsoluteFill>
      </Dark>
    );
  }
  const open = id === "m09" ? sp(0.5, cue(w, "there is", 1.7) + 0.4) : 1, a = cue(w, "i shall never", 1.5), word = id === "f09" ? "forget" : "forgive", at = cue(w, word, 2.2), flip = id === "f09" ? sp(at - 0.35, at + 0.15) : 1;
  const S: React.CSSProperties = { fontFamily: DISPLAY_FONT, fontWeight: 700, fontStyle: "italic", fontSize: 104, color: INK, whiteSpace: "nowrap" };
  const said = ["I", "shall", "never", word, "him"], times = [a, a + 0.24, cue(w, "never", a + 0.4), at, cue(w, "him", at + 0.4)];
  return (
    <Dark warm>
      <AbsoluteFill style={{ transform: `scale(${mix(1, 1.06, t / L)})`, perspective: 2400 }}>
        <Paper style={{ left: 260, top: 180, width: 1400, height: 720, borderRadius: 10 }}>
          <Lines rows={[90, 150, 540, 600]} left={120} width={1160} o={0.13} />
          {id === "m09" ? <div style={{ position: "absolute", left: 0, width: "100%", top: 300, textAlign: "center", ...S, filter: "blur(23px)" }}>I xhaxx nexex xxxxxxx hxx</div>
            : <div style={{ position: "absolute", left: 0, width: "100%", top: 290, display: "flex", justifyContent: "center", gap: 28, ...S }}>{said.map((x, i) => x === word ? <span key={i} style={{ color: RUST, display: "inline-block", opacity: id === "f09" ? 1 : r(times[i] - 0.1, 0.3), transform: `rotateX(${id === "f09" ? (flip < 0.5 ? flip * 180 : (1 - flip) * 180) : 0}deg)` }}>{id === "f09" && flip < 0.5 ? "forgive" : word}</span> : <span key={i} style={{ opacity: id === "f09" ? 1 : r(times[i] - 0.1, 0.3) }}>{x}</span>)}</div>}
        </Paper>
        {open < 1 ? <div style={{ position: "absolute", left: 260, top: 180, width: 1400, height: 720, borderRadius: 10, background: "linear-gradient(100deg,#3B2A22,#5A4236 30%,#432F26)", boxShadow: "0 26px 60px rgba(0,0,0,0.6)", transformOrigin: "50% 0", transform: `rotateX(${open * 112}deg)`, opacity: Math.max(0, Math.min(1, (0.86 - open) / 0.26)) }}><div style={{ position: "absolute", inset: 34, border: "4px solid rgba(220,190,140,0.35)", borderRadius: 6 }} /></div> : null}
      </AbsoluteFill>
      {id === "m09" ? null : <div style={note}>{id === "f08" ? "As printed by Cambridge's polar institute" : "As printed by his biographer, Roland Huntford"}</div>}
    </Dark>
  );
};

// ---------- p02: twenty-seven collars ----------
export const Dogs: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const n = cue(w, "twentyseven dogs", 2.4), s = cue(w, "are shot", 4.3), still = sp(s, s + 1.4);
  const X = (i: number) => 190 + (i % 9) * 192, Y = (i: number) => { const u = (i % 9) / 8; return 210 + Math.floor(i / 9) * 250 + 52 * 4 * u * (1 - u); };
  return (
    <AbsoluteFill>
      <Snow z={mix(1.5, 1.3, t / L)} />
      <AbsoluteFill style={{ background: "#22313F", opacity: mix(0.06, 0.34, still) }} />
      <Svg>
        <g transform={`translate(960 540) scale(${mix(1.1, 0.98, t / L)}) translate(-960 -540)`}>
          {[0, 1, 2].map((k) => <path key={k} d={`M 60 ${200 + k * 250} Q 960 ${200 + k * 250 + 116} 1860 ${200 + k * 250}`} fill="none" stroke="#5B452C" strokeWidth={8} />)}
          {Array.from({ length: 27 }, (_, i) => {
            const o = interpolate(t, [0.1 + (i / 26) * (n + 0.3), 0.35 + (i / 26) * (n + 0.3)], [0, 1], clamp), sw = (Math.sin(t * 2.3 + X(i) * 0.006 + random("q" + i)) * 15 + 7) * mix(1, 0.3, still);
            return o <= 0 ? null : (
              <g key={i} opacity={o} transform={`translate(${X(i)} ${Y(i)}) rotate(${sw})`}>
                <path d="M 0 0 V 26" stroke={INK} strokeWidth={6} /><ellipse cx={0} cy={76} rx={44} ry={50} fill="none" stroke="rgba(42,62,90,0.3)" strokeWidth={17} transform="translate(13 9)" />
                <ellipse cx={0} cy={76} rx={44} ry={50} fill="none" stroke="#5A3A22" strokeWidth={17} /><ellipse cx={0} cy={76} rx={44} ry={50} fill="none" stroke="#8C6240" strokeWidth={5} />
                <rect x={-14} y={112} width={28} height={28} rx={4} fill="none" stroke="#C4CDD3" strokeWidth={6} />
              </g>
            );
          })}
        </g>
      </Svg>
      <div style={{ position: "absolute", left: 0, width: 1920, top: 350, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 360, lineHeight: 1, color: INK, fontVariantNumeric: "lining-nums", textShadow: "0 0 70px #D5DEE6, 0 0 30px #D5DEE6, 0 0 12px #D5DEE6", ...reveal(r(n - 0.05, 0.4)) }}>27</div>
    </AbsoluteFill>
  );
};

// ---------- p04: the floe gets smaller ----------
export const Floe: React.FC<G> = ({ say, w }) => {
  const { t, L, sp, r } = useS();
  const M = say.split(" · "), b = cue(w, "he only tells", 3.4), step = [0, 0.95, 1.95], k = t < step[1] ? 0 : t < step[2] ? 1 : 2;
  const s = 1.32 - 0.34 * sp(step[1] - 0.3, step[1] + 0.3) - 0.3 * sp(step[2] - 0.3, step[2] + 0.3), z = mix(1, 1.5, sp(b - 0.3, L));
  const P = Array.from({ length: 34 }, (_, i) => { const a = (i / 34) * Math.PI * 2, q = 1 + (random("fl" + i) - 0.5) * 0.2 + 0.1 * Math.sin(a * 3); return [Math.cos(a) * 590 * q, Math.sin(a) * 390 * q]; });
  return (
    <AbsoluteFill style={{ background: "#102535" }}>
      <Svg>
        <g transform={`translate(960 540) scale(${z}) translate(${-960 + 150 * (z - 1)} ${-540 - 110 * (z - 1)})`}>
          <Plates gap={(x, y) => { const d = Math.hypot((x - 960) / 590, (y - 540) / 390); return d < s * 1.16 ? 1 : 0.2 + 0.2 * random(`e${Math.round(x)}`); }} n={17} seed="o" turn={4 * Math.sin(t * 0.6)} />
          <g transform={`translate(960 540) rotate(${t * 0.6})`}>
            <path d={line(P.map((q) => [q[0] * s + 14, q[1] * s + 20])) + "Z"} fill="rgba(3,10,18,0.6)" /><path d={line(P.map((q) => [q[0] * s, q[1] * s])) + "Z"} fill="#E3EAF0" stroke="#B5C5D1" strokeWidth={9} strokeLinejoin="round" />
            {[[-150, -60], [-40, -100], [70, -66], [-90, 50], [40, 46]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y})`}><path d="M -34 26 L 40 60 L 70 30 L 34 -20 Z" fill="rgba(42,62,90,0.35)" /><path d="M -38 -26 H 38 V 26 H -38 Z" fill="#C9B48F" stroke={INK} strokeWidth={4} /><path d="M -38 0 H 38" stroke={INK} strokeWidth={4} /></g>)}
            <Boat x={170} y={100} s={0.44} rot={12} /><Boat x={200} y={10} s={0.42} rot={-8} /><Boat x={-210} y={104} s={0.42} rot={20} />
            {Array.from({ length: 27 }, (_, i) => <Man key={i} x={(random("mx" + i) - 0.5) * 470} y={(random("my" + i) - 0.5) * 270} rot={random("mr" + i) * 360} s={0.5} />)}
            <Man x={-196} y={-8} rot={170} who="mc" s={0.66} />
          </g>
        </g>
      </Svg>
      <div style={{ position: "absolute", left: 0, width: 1920, bottom: 70, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 90, letterSpacing: 10, color: "#fff", textShadow: "0 4px 24px #000, 0 0 10px rgba(0,0,0,0.8)", opacity: 1 - 0.0 * r(0) }}>{M[k]}</div>
    </AbsoluteFill>
  );
};

// ---------- the dark sea: p08, e02, l15 ----------
const ELE: [number, number] = [-54.9, -61.1], SG: [number, number] = [-37.3, -54.15];
const SeaMap: React.FC<{ K: number; cx: number; cy: number; children?: React.ReactNode; tilt?: number; z?: number }> = ({ K, cx, cy, children, tilt = 0, z = 1 }) => {
  const { t } = useS();
  const d = (coast.weddell_land as number[][][]).map((p) => line(p.map((q) => xy(q[0], q[1], K, cx, cy))) + "Z").join("");
  return (
    <AbsoluteFill style={{ background: "#08121B", perspective: 1500 }}>
      <AbsoluteFill style={{ transform: `rotateX(${tilt}deg) scale(${z})`, transformOrigin: "50% 60%" }}>
        <svg viewBox="-700 -900 3320 2900" style={{ position: "absolute", left: -700, top: -900, width: 3320, height: 2900 }}>
          <rect x={-700} y={-900} width={3320} height={2900} fill={SEA} />
          {Array.from({ length: 130 }, (_, i) => { const x = -700 + random("wx" + i) * 3300 + Math.sin(t * 0.8 + i) * 16, y = -900 + random("wy" + i) * 2900, l = 50 + random("wl" + i) * 110; return <path key={i} d={`M ${x} ${y} q ${l / 4} -13 ${l / 2} 0 q ${l / 4} 13 ${l / 2} 0`} fill="none" stroke="#3B586E" strokeWidth={4} opacity={0.25 + 0.3 * Math.sin(t * 1.3 + i * 2)} />; })}
          <path d={d} fill="#5C7385" stroke="#A9BDCB" strokeWidth={3} strokeLinejoin="round" />
          {children}
        </svg>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
const Lbl: React.FC<{ x: number; y: number; s: string; o?: number; a?: "start" | "middle" | "end"; size?: number; c?: string }> = ({ x, y, s, o = 1, a = "start", size = 52, c = PALE }) => <text x={x} y={y} textAnchor={a} fontFamily={DATA_FONT} fontWeight={800} fontSize={size} letterSpacing={3} fill={c} stroke={SEA} strokeWidth={9} paintOrder="stroke" opacity={o}>{s}</text>;
const Glow: React.FC<{ x: number; y: number; t: number; c?: string; r?: number }> = ({ x, y, t, c = "#FFD58F", r = 11 }) => <><circle cx={x} cy={y} r={r + 9 + 5 * Math.sin(t * 3)} fill={c} opacity={0.25} /><circle cx={x} cy={y} r={r} fill={c} /></>;
export const Island: React.FC<G> = ({ w }) => {   // p08. The dashed tracks stand for "ships pass far away": they are not recorded routes
  const { t, L, r } = useS();
  const u = interpolate(t, [0, L], [0, 1], { ...clamp, easing: (x) => 1 - (1 - x) ** 2 }), K = 2 ** mix(3.1, -0.9, u), e = xy(ELE[0], ELE[1], 1, 0, 0), cx = 960 - e[0] * K, cy = 540 - e[1] * K, b = cue(w, "nobody will think", 2);
  const P = (lon: number, lat: number) => xy(lon, lat, K, cx, cy);
  return (
    <SeaMap K={K} cx={cx} cy={cy}>
      {[[[-75, -57], [-67, -56.6], [-58, -53], [-48, -46]], [[-37, -54], [-46, -52.6], [-58, -51.2]]].map((q, i) => <path key={i} d={line(q.map((v) => P(v[0], v[1])))} fill="none" stroke={PALE} strokeWidth={5} strokeDasharray="22 20" strokeDashoffset={-t * 60} opacity={0.75 * r(b - 0.6, 0.6)} />)}
      <Glow x={960} y={540} t={t} c="#fff" /><Lbl x={960} y={476} a="middle" s="ELEPHANT ISLAND" size={64} o={r(0.4, 0.4)} />
    </SeaMap>
  );
};
export const SeaRoute: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const a = cue(w, "south georgia", 2.8), m = cue(w, "eight hundred", 4.4), K = 0.98, p0 = xy(ELE[0], ELE[1], K, 960, 540), p1 = xy(SG[0], SG[1], K, 960, 540), dx = 960 - (p0[0] + p1[0]) / 2, dy = 560 - (p0[1] + p1[1]) / 2, A = [p0[0] + dx, p0[1] + dy], Z = [p1[0] + dx, p1[1] + dy], u = sp(a + 0.3, L + 1.5);
  const C = [(A[0] + Z[0]) / 2 - 60, (A[1] + Z[1]) / 2 - 90], q = (k: number, i: 0 | 1) => (1 - k) ** 2 * A[i] + 2 * k * (1 - k) * C[i] + k * k * Z[i], path = Array.from({ length: 41 }, (_, i) => [q((i / 40) * u, 0), q((i / 40) * u, 1)]);
  return (
    <AbsoluteFill>
      <SeaMap K={K} cx={960 + dx} cy={540 + dy} tilt={mix(8, 34, sp(0, L * 0.7))} z={mix(1.0, 1.16, t / L)}>
        {[0, 1, 2].map((i) => <circle key={i} cx={Z[0]} cy={Z[1]} r={26 + i * 26 + 5 * Math.sin(t * 3 - i)} fill="none" stroke="#FFD58F" strokeWidth={5} opacity={r(a - 0.1, 0.4) * (0.9 - i * 0.25)} />)}
        {u > 0 ? <path d={line(path)} fill="none" stroke={PALE} strokeWidth={9} strokeDasharray="6 15" strokeLinecap="round" /> : null}
        <Glow x={A[0]} y={A[1]} t={t} c="#fff" /><Lbl x={A[0] - 30} y={A[1] + 92} s="ELEPHANT ISLAND" o={r(0.2, 0.4)} /><Lbl x={Z[0] + 20} y={Z[1] - 104} a="middle" s="SOUTH GEORGIA" o={r(a - 0.1, 0.4)} c="#FFD58F" />
      </SeaMap>
      <div style={{ position: "absolute", left: 110, top: 90, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 132, letterSpacing: 2, color: "#fff", textShadow: "0 4px 30px #000", fontVariantNumeric: "tabular-nums", ...reveal(r(m - 0.2, 0.3)) }}>{Math.round(800 * sp(m - 0.2, m + 0.8))} miles</div>
    </AbsoluteFill>
  );
};
// l15. Start points are real (South Georgia, Uruguay by way of the Falklands, Punta Arenas twice). Where the first three turn back is drawn near the ice edge, not plotted
export const FourTries: React.FC<G> = ({ w }) => {
  const { t, L, sp } = useS();
  const a = Math.max(0.2, cue(w, "needs four", 1.1) - 0.5), K = 0.62, cx = 1010, cy = 1000, P = (lon: number, lat: number) => xy(lon, lat, K, cx, cy), E = P(ELE[0], ELE[1]), step = (L - a - 0.5) / 4;
  const R: { q: [number, number][]; n: [number, number] }[] = [{ q: [[-37, -54], [-44, -57.5], [-51, -60], [-53, -58.5], [-56.5, -53]], n: [-41.5, -55.3] }, { q: [[-57.5, -51.5], [-55.6, -56], [-55, -60], [-56.2, -58.6], [-58.4, -52.6]], n: [-54.3, -55.2] }, { q: [[-70.9, -53.2], [-66, -56.6], [-59, -60.2], [-61, -57.4], [-61.5, -52.4]], n: [-62.2, -56.6] }, { q: [[-70.9, -53.2], [-68, -56.4], [-62, -60.6], [-55.2, -61.1]], n: [-63.5, -61.7] }];
  return (
    <SeaMap K={K} cx={cx} cy={cy} z={mix(1, 1.05, t / L)}>
      {R.map((x, i) => { const u = sp(a + i * step, a + (i + 1) * step + (i === 3 ? 0 : 0.15)), good = i === 3, m = P(x.n[0], x.n[1]); return u > 0 ? <g key={i} opacity={good || t < a + (i + 1) * step + 0.3 ? 1 : 0.5}><Draw p={x.q.map((v) => P(v[0], v[1]))} u={u} color={good ? "#FFD58F" : "#B7C7D3"} w={good ? 14 : 8} /><Lbl x={m[0]} y={m[1]} a="middle" s={String(i + 1)} size={78} c={good ? "#FFD58F" : PALE} /></g> : null; })}
      <Glow x={E[0]} y={E[1]} t={t} c="#fff" r={13} /><Lbl x={E[0] + 44} y={E[1] + 62} s="ELEPHANT ISLAND" size={50} />
    </SeaMap>
  );
};

// ---------- l17: half of the expedition; w01: New Zealand ----------
export const Lights: React.FC<{ n: number; x: number; y: number; s: number; t: number; seed?: string; u?: number }> = ({ n, x, y, s, t, seed = "L", u = 1 }) => <>{Array.from({ length: n }, (_, i) => (i / n < u ? <g key={i} transform={`translate(${x + (random(seed + "x" + i) - 0.5) * s} ${y + (random(seed + "y" + i) - 0.5) * s * 0.7})`}><circle r={13} fill="#FFD58F" opacity={0.22 + 0.06 * Math.sin(t * 3 + i)} /><circle r={5.5} fill="#FFE7BD" /></g> : null))}</>;
export const RossMap: React.FC<G> = ({ w }) => {
  const { t, L, sp, r } = useS();
  const a = cue(w, "on the other side", 4), b = cue(w, "a second group", 6.6), v: View = { S: mix(25, 20, sp(0, 3)), x: 960, y: mix(620, 500, sp(0, 3)) }, W = on(v, pol(-71, -47)), R = on(v, pol(-77.6, 166.4)), d = sp(cue(w, "leave food", 8.1), L);
  const depot = [[-77.8, 166.7], [-79, 170], [-80, 172], [-81.5, 175], [-83.5, 172]].map((q) => on(v, pol(q[0], q[1])));
  return (
    <Dark>
      <Polar v={v} dark />
      <Svg>
        <Lights n={28} x={W[0]} y={W[1]} s={110} t={t} /><g opacity={r(b - 0.3, 0.6)}><Lights n={10} x={R[0] + 4} y={R[1] + 26} s={64} t={t} seed="R" /></g>
        {depot.map((q, i) => <circle key={i} cx={q[0]} cy={q[1]} r={7} fill={PALE} opacity={i && d * 4 > i - 0.5 ? 1 : 0} />)}
      </Svg>
      <div style={{ position: "absolute", right: 1920 - W[0] - 150, top: W[1] - 150, whiteSpace: "nowrap", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 54, letterSpacing: 3, color: PALE, ...reveal(r(0.2, 0.4)) }}>THE 28 ON THE ICE</div>
      <div style={{ position: "absolute", left: R[0] + 90, top: R[1] + 6, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 64, letterSpacing: 3, color: "#FFD58F", ...reveal(r(Math.max(a, b - 0.3), 0.4)) }}>THE ROSS SEA PARTY</div>
    </Dark>
  );
};
export const NzMap: React.FC<G> = ({ w }) => {   // no line between the two places: he went home to Britain first
  const { t, L, sp, r } = useS();
  const a = cue(w, "new zealand", 1.4), b = cue(w, "in wellington", 3.7), u = sp(0.1, a + 0.9), z = sp(b - 0.4, b + 1), S = -(mix(15, 58, u) + 26 * z), n = pol(-41.3, 174.8), v: View = { S, x: mix(960, 900 - n[0] * S, u), y: mix(560, 560 - n[1] * S, u) }, p = on(v, n);
  return (
    <Dark>
      <Polar v={v} dark />
      <Svg><g opacity={r(b, 0.4)}><Glow x={p[0]} y={p[1]} t={t} c={AMBER} r={15} /></g></Svg>
      <div style={{ position: "absolute", left: p[0] + 56, top: p[1] - 48, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 72, letterSpacing: 3, color: "#fff", textShadow: "0 3px 20px #000", ...reveal(r(b, 0.4)) }}>WELLINGTON</div>
      <div style={{ position: "absolute", left: 110, top: 90, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 60, letterSpacing: 6, color: PALE, ...reveal(r(a, 0.4)) }}>NEW ZEALAND</div>
      <AbsoluteFill style={{ background: "#0A131C", opacity: interpolate(t, [L - 0.25, L], [0, 0.35], clamp) }} />
    </Dark>
  );
};
