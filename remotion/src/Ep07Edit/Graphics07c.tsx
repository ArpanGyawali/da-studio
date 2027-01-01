import React from "react";
import { AbsoluteFill, Freeze, interpolate, random, Sequence, staticFile } from "remotion";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { reveal } from "../Ep04/style";
import { ClipVideo } from "../Episode/shots";
import coast from "./coast07.json";
import { AMBER, B, Boat, cue, type G, GFX, INK, Man, mix, note, Snow, SOFT, Steps, Svg, useS } from "./Graphics07";
import { Dark, Days, Dogs, Drift, Floe, Food, Forgive, FourTries, Island, Lines, March, NewShip, Nothing, NzMap, Paper, Polar, Quote, RossMap, RUST, SeaRoute, ThreeTimes, Tools, TwoLines } from "./Graphics07b";

// Episode 07 graphics, third part: choosing the crew, the boat's deck, South Georgia, the letter, the medal, the years after.
const GLOW = "#FFD58F";
const label = (s: string, x: number, y: number, o: number, c = INK, size = 64, a: "left" | "center" | "right" = "center"): React.ReactNode => (
  <div key={s} style={{ position: "absolute", left: a === "left" ? x : a === "right" ? x - 1400 : x - 700, width: 1400, textAlign: a, top: y, fontFamily: DATA_FONT, fontWeight: 800, fontSize: size, letterSpacing: 3, color: c, textShadow: c === INK || c === RUST ? "0 0 24px #E8EFF5, 0 0 9px #E8EFF5" : "0 3px 18px #000", ...reveal(o) }}>{s}</div>
);

// ---------- e03 to e08: six places ----------
const SEAT: [number, number][] = [[-116, 0], [-46, -19], [-46, 19], [36, -19], [36, 19], [108, 0]];
const Shingle: React.FC<{ z?: number }> = ({ z = 1.3 }) => {   // the beach, with the sea on the right
  const { t } = useS();
  const edge = (o: number) => `M ${1560 + o} -20 ` + Array.from({ length: 12 }, (_, i) => `Q ${1560 + o + (i % 2 ? 46 : -34) + Math.sin(t * 1.1 + i) * 12} ${i * 100 + 30} ${1560 + o} ${i * 100 + 80}`).join(" ") + " L 1960 1200 L 1960 -20 Z";
  return <><Snow z={z} /><Svg><path d={edge(0)} fill="#B7C7D3" /><path d={edge(46)} fill="#5B7486" /><path d={edge(110)} fill="#22394B" /></Svg></>;
};
export const SixSeats: React.FC<G> = ({ line, w }) => {
  const { t, L, sp, r } = useS();
  if (line === "e03") {
    const a = 0.05, b = cue(w, "twentytwo", 1.2);
    return (
      <AbsoluteFill>
        <Shingle />
        <Svg>
          <g transform={`translate(960 540) scale(${mix(1, 1.05, t / L)}) translate(-960 -540)`}>
            <Boat x={1180} y={420} s={1.6} />
            {SEAT.map(([x, y], i) => { const o = r(a + i * 0.1, 0.2); return <circle key={i} cx={1180 + x * 1.6} cy={420 + y * 1.5} r={19} fill={GLOW} stroke={INK} strokeWidth={4} opacity={o} />; })}
            {Array.from({ length: 28 }, (_, i) => <Man key={i} x={190 + (i % 7) * 86 + (random("sx" + i) - 0.5) * 34} y={300 + Math.floor(i / 7) * 100 + (random("sy" + i) - 0.5) * 30} rot={(random("sr" + i) - 0.5) * 50} s={1.15} who={i === 21 ? "mc" : undefined} />)}
          </g>
        </Svg>
        {label("6 GO", 1180, 620, r(a + 0.15, 0.3), INK, 92)}{label("22 WAIT", 450, 760, r(b, 0.3), INK, 92)}
      </AbsoluteFill>
    );
  }
  const e4 = line === "e04", e5 = line === "e05", bx = 1060, by = 500, S = 2.9;
  const step = e4 ? sp(cue(w, "many", 2.3), cue(w, "many", 2.3) + 1.3) : 1, lead = e4 ? sp(cue(w, "he can only", 4.5) - 0.5, cue(w, "he can only", 4.5) + 0.5) : 1, five = cue(w, "five", 5.2);
  const yes = line === "e08" ? cue(w, "said yes", 2.7) : 0, go = line === "e08" ? sp(yes + 0.1, Math.min(L - 0.5, yes + 1.7)) : 0, place = e5 ? cue(w, "get a place", 5.3) : 0;
  const seat = (i: number): [number, number] => [bx + SEAT[i][0] * S, by + SEAT[i][1] * S * 0.95];
  const Z = mix(1, 1.08, t / L), target = seat(4);
  return (
    <AbsoluteFill>
      <Shingle z={1.9} />
      <Svg>
        <g transform={`translate(960 540) scale(${Z}) translate(-960 -540)`}>
          <Boat x={bx} y={by} s={S} />
          {SEAT.map((_, i) => {
            if (i === 0 && lead > 0.98) return null;
            const [x, y] = seat(i), key = i === 4 && !e4, hot = key ? (e5 ? r(place, 0.5) : 1 - go) : 0;
            return <g key={i}>{hot > 0 ? <circle cx={x} cy={y} r={54 + 6 * Math.sin(t * 5)} fill={GLOW} opacity={0.5 * hot} /> : null}<circle cx={x} cy={y} r={34} fill={hot > 0 ? GLOW : "#D9CFBC"} fillOpacity={hot > 0 ? 0.4 + 0.6 * hot : e4 ? 0.85 : 0.5} stroke={INK} strokeWidth={5} strokeDasharray="13 9" /></g>;
          })}
          {(() => { const [x, y] = seat(0); return <Man x={mix(400, x, lead)} y={mix(930, y, lead)} rot={lead < 1 ? -35 : 0} s={1.75} walk={lead < 1 ? t : 0} />; })()}
          {line !== "e08" ? Array.from({ length: e4 ? 15 : 9 }, (_, i) => { const up = e4 ? (i % 3 ? step : 0) : 0; return <Man key={i} x={150 + (i % 3) * 105 + up * 95 + (random("vx" + i) - 0.5) * 26} y={(e4 ? 190 : 150) + Math.floor(i / 3) * 145 + (random("vy" + i) - 0.5) * 26} rot={(random("vr" + i) - 0.5) * 30} s={1.5} walk={up > 0 && up < 1 ? t : 0} />; }) : null}
          {!e4 ? <>{go > 0 ? <Steps a={[330, 860]} b={target} u={go * 0.72} s={1.8} /> : null}<Man x={mix(330, target[0], go)} y={mix(860, target[1], go)} rot={mix(-40, go > 0.95 ? 0 : -30, go)} who="mc" s={1.95} walk={go > 0 && go < 1 ? t : 0} /></> : null}
        </g>
      </Svg>
      {e4 ? label("5 PLACES", bx, 790, r(five - 0.1, 0.3), INK, 110) : null}
      {line === "e08" ? <div style={{ position: "absolute", left: 0, width: 1920, top: 770, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 210, lineHeight: 1, color: INK, textShadow: "0 0 50px #E8EFF5, 0 0 18px #E8EFF5", ...reveal(r(yes, 0.25)) }}>“Yes.”</div> : null}
    </AbsoluteFill>
  );
};

// ---------- e09: one man, two reasons ----------
export const TwoReasons: React.FC<G> = ({ say, w }) => {
  const { t, L, r } = useS();
  const [A, Bb] = say.split(" · "), a = cue(w, "in the boat", 4.2), b = cue(w, "under control", 6.2), c = cue(w, "both", 7.4);
  const first = Math.max(r(a - 2.4, 0.8) * (1 - r(b - 0.9, 0.5)), r(c - 0.1, 0.5)), second = r(b - 0.9, 0.6), z = mix(1, 1.07, t / L);
  const shade = (d: 1 | -1, o: number) => <path d={`M ${960 + d * 20} 462 Q ${960 + d * 330} 408 ${960 + d * 720} 424 Q ${960 + d * 770} 520 ${960 + d * 720} 616 Q ${960 + d * 330} 632 ${960 + d * 20} 578 Z`} fill="rgba(30,48,72,0.62)" opacity={o} />;
  const beam = (d: 1 | -1, o: number) => <AbsoluteFill style={{ opacity: o, background: `radial-gradient(1100px 900px at ${d > 0 ? 0 : 100}% 48%, rgba(255,226,160,0.85), rgba(255,226,160,0) 75%)` }} />;
  return (
    <AbsoluteFill>
      <Snow z={2.4 * z} />
      <AbsoluteFill style={{ background: "#1C2C3C", opacity: 0.42 - 0.12 * Math.min(1, first + second) }} />
      {beam(1, first)}{beam(-1, second)}
      <Svg>
        <g transform={`translate(960 520) scale(${z}) translate(-960 -520)`}>
          {shade(1, first)}{shade(-1, second)}
          <g transform="translate(960 520) scale(3.6)"><ellipse rx={12} ry={21} fill={AMBER} stroke={INK} strokeWidth={2.5} /><circle cx={2} r={9} fill="#F6B45C" stroke={INK} strokeWidth={2} /></g>
        </g>
      </Svg>
      {label(A, 1390, 735, r(a, 0.4) * Math.min(1, first + 0.35), "#fff", 62)}{label(Bb, 500, 735, r(b - 0.1, 0.4), "#fff", 62)}
    </AbsoluteFill>
  );
};

// ---------- e10: a deck out of scraps ----------
export const Parts: React.FC<G> = ({ say, w }) => {
  const { t, L, sp, r } = useS();
  const N = say.split(" · "), at = [cue(w, "runners", 4.8), cue(w, "lids", 6.85), cue(w, "canvas", 9.8)], now = t < at[1] - 0.3 ? 0 : t < at[2] - 0.3 ? 1 : 2, c = sp(at[2] - 0.5, L - 0.15);
  const drop = (i: number, d = 0) => { const u = sp(at[i] - 0.35 + d, at[i] + 0.25 + d); return { u, tr: `translate(${(1 - u) * 60} ${(1 - u) * -240}) scale(${1 + 0.25 * (1 - u)})`, o: Math.min(1, u * 3) }; };
  const wood = (x: number, y: number, ww: number, h: number, f: string) => <><rect x={x + 9} y={y + 12} width={ww} height={h} fill="rgba(20,34,50,0.4)" /><rect x={x} y={y} width={ww} height={h} rx={3} fill={f} stroke={INK} strokeWidth={4} /><path d={`M ${x + 10} ${y + h * 0.35} H ${x + ww - 12} M ${x + 20} ${y + h * 0.7} H ${x + ww - 30}`} stroke="rgba(40,26,14,0.35)" strokeWidth={3} /></>;
  return (
    <AbsoluteFill>
      <Snow z={1.9} />
      <Svg>
        <g transform={`translate(960 480) scale(${mix(0.98, 1.05, t / L)}) translate(-960 -480)`}>
          <g transform="translate(960 480) scale(4.1)"><path d="M -180 0 Q -90 -52 0 -52 Q 90 -52 180 0 Q 90 52 0 52 Q -90 52 -180 0 Z" fill="rgba(42,62,90,0.35)" transform="translate(7 9)" /><path d="M -180 0 Q -90 -52 0 -52 Q 90 -52 180 0 Q 90 52 0 52 Q -90 52 -180 0 Z" fill="#E9E4D8" stroke={INK} strokeWidth={2.2} /><path d="M -166 0 Q -84 -43 0 -43 Q 84 -43 166 0 Q 84 43 0 43 Q -84 43 -166 0 Z" fill="#3D3226" stroke={INK} strokeWidth={1.4} />{[-90, -30, 30, 90].map((q) => <rect key={q} x={q - 4} y={-(Math.abs(q) > 60 ? 27 : 39)} width={8} height={2 * (Math.abs(q) > 60 ? 27 : 39)} fill="#8D7757" stroke={INK} strokeWidth={0.8} />)}</g>
          {[-64, 0, 64].map((y, i) => { const d = drop(0, i * 0.12); return d.u > 0 ? <g key={y} transform={d.tr} opacity={d.o}>{wood(960 - (i === 1 ? 560 : 440), 480 + y - 15, i === 1 ? 1120 : 880, 30, "#B08B5E")}</g> : null; })}
          {Array.from({ length: 9 }, (_, i) => { const d = drop(1, i * 0.07), x = 560 + i * 91, h = 300 - Math.abs(i - 4) * 27; return d.u > 0 ? <g key={i} transform={d.tr} opacity={d.o}><g transform={`rotate(${(random("lid" + i) - 0.5) * 7} ${x} 480)`}>{wood(x - 37, 480 - h / 2, 74, h, ["#C9A877", "#BD9A68", "#D2B486"][i % 3])}</g></g> : null; })}
          {c > 0 ? <g><defs><clipPath id="hull7"><path transform="translate(960 480) scale(4.1)" d="M -172 0 Q -86 -47 0 -47 Q 86 -47 172 0 Q 86 47 0 47 Q -86 47 -172 0 Z" /></clipPath></defs><g clipPath="url(#hull7)"><rect x={200} y={200} width={60 + 1460 * c} height={560} fill="#D8D0BC" />{Array.from({ length: 16 }, (_, i) => (270 + i * 92 < 240 + 1460 * c ? <path key={i} d={`M ${270 + i * 92} 220 q 18 260 -6 540`} stroke="#AFA48A" strokeWidth={5} fill="none" /> : null))}</g>{c < 0.99 ? <rect x={232 + 1460 * c} y={230} width={60} height={500} rx={28} fill="#C4B999" stroke={INK} strokeWidth={4} /> : null}</g> : null}
        </g>
      </Svg>
      {N.map((s, i) => label(s, 960, 820, now === i ? r(at[i] - 0.1, 0.25) : 0, INK, 92))}
    </AbsoluteFill>
  );
};

// ---------- l01, l09: South Georgia (equal scale both ways at 54.4 S) ----------
const GEO = (coast as unknown as { georgia_land: number[][][] }).georgia_land;
const KH: [number, number] = [-37.2, -54.14], ST: [number, number] = [-36.7, -54.16];
export const SgMap: React.FC<G> = ({ line, w }) => {
  const { t, L, sp, r } = useS();
  const late = line === "l09", K = mix(late ? 1020 : 940, late ? 1060 : 1040, t / L), cx = late ? 1000 : 960, cy = late ? 640 : 520, c0: [number, number] = late ? [-37.25, -54.2] : [-36.95, -54.25];
  const P = (lon: number, lat: number): [number, number] => [cx + (lon - c0[0]) * 0.582 * K, cy - (lat - c0[1]) * K];
  const d = GEO.map((p) => p.map((q, i) => { const v = P(q[0], q[1]); return `${i ? "L" : "M"}${v[0].toFixed(1)} ${v[1].toFixed(1)}`; }).join("") + "Z").join("");
  const a = cue(w, late ? "winter" : "they have landed", 0.3), b = cue(w, late ? "to sail" : "the whaling", 3.2), k = P(...KH), s = P(...ST), u = late ? sp(b - 0.1, L - 0.4) : 0, over = late ? sp(a - 0.3, a + 1) : 0;
  // l09: the letter tells him to sail for the east coast and gives no track; this is the short way round, as a dashed line
  const way = ([[-37.3, -54.17], [-37.55, -54.19], [-37.95, -54.12], [-38.14, -54.0], [-37.95, -53.92], [-37.4, -53.93], [-36.85, -54.02], [-36.6, -54.13], [-36.68, -54.155]] as [number, number][]).map((q) => P(q[0], q[1])), i = u * (way.length - 1), n = Math.min(way.length - 2, Math.floor(i)), bt = [mix(way[n][0], way[n + 1][0], i - n), mix(way[n][1], way[n + 1][1], i - n)];
  const trail = [...way.slice(0, n + 1), bt].map((q, j) => `${j ? "L" : "M"}${q[0]} ${q[1]}`).join("");
  return (
    <AbsoluteFill style={{ background: "#17303F" }}>
      <AbsoluteFill style={{ background: "#C9D6E0", opacity: late ? 0.42 * (1 - over) : 0 }} />
      <Svg>
        <path d={d} fill="rgba(0,0,0,0.4)" transform="translate(12 15)" /><path d={d} fill="#DCE5EC" stroke="#8FA6B8" strokeWidth={4} strokeLinejoin="round" />
        {Array.from({ length: 27 }, (_, j) => { const q = j / 26, [x, y] = P(mix(-37.42, -36.0, q) + (random("pk" + j) - 0.5) * 0.1, mix(-54.06, -54.62, q) + (random("pl" + j) - 0.5) * 0.1), h = 44 + random("ph" + j) * 44; return Math.hypot(x - k[0], y - k[1]) < 62 || Math.hypot(x - s[0], y - s[1]) < 70 ? null : <g key={j} transform={`translate(${x} ${y})`}><path d={`M 0 ${-h} L ${h * 0.72} 12 H 0 Z`} fill="#7F93A3" /><path d={`M 0 ${-h} L ${-h * 0.72} 12 H 0 Z`} fill="#F5F8FB" /><path d={`M ${-h * 0.72} 12 L 0 ${-h} L ${h * 0.72} 12`} fill="none" stroke={INK} strokeWidth={4} strokeLinejoin="round" /></g>; })}
        {u > 0 ? <><path d={trail} fill="none" stroke={AMBER} strokeWidth={9} strokeDasharray="20 14" /><g transform={`translate(${bt[0]} ${bt[1]})`}><circle r={17} fill={AMBER} stroke="#fff" strokeWidth={4} /></g></> : null}
        {[[0, 0], [-10, 46], [18, -36]].map(([x, y], j) => <g key={j} opacity={r((late ? 0.2 : b - 0.2) + j * 0.15, 0.3)}><circle cx={s[0] + x} cy={s[1] + y} r={25 + 3 * Math.sin(t * 3 + j)} fill={GLOW} opacity={0.35} /><circle cx={s[0] + x} cy={s[1] + y} r={11} fill="#FFC766" stroke={INK} strokeWidth={3} /></g>)}
        <circle cx={k[0]} cy={k[1]} r={18} fill={late ? AMBER : INK} stroke="#fff" strokeWidth={5} />{late ? null : <circle cx={k[0]} cy={k[1]} r={18 + ((t * 0.7) % 1) * 60} fill="none" stroke="#fff" strokeWidth={4} opacity={1 - ((t * 0.7) % 1)} />}
      </Svg>
      {late ? <>{label("AFTER THE WINTER", 960, 70, r(a - 0.1, 0.4), "#fff", 76)}</> : <>{label("THEY ARE HERE", k[0] - 330, k[1] + 150, r(a + 0.1, 0.4), "#fff", 62, "center")}{label("HELP IS HERE", s[0] + 60, s[1] - 250, r(b, 0.4), GLOW, 62, "left")}</>}
    </AbsoluteFill>
  );
};

// ---------- l03: screws through the sole ----------
export const Boot: React.FC<G> = ({ w }) => {
  const { t, L } = useS();
  const a = cue(w, "screws", 1.2), P: [number, number][] = [[-250, -62], [-250, 62], [-120, -88], [-120, 88], [40, -66], [40, 66], [330, -52], [330, 52]];
  const sole = "M -400 0 C -400 -130 -270 -160 -110 -146 C 30 -132 90 -92 190 -92 C 270 -92 300 -106 350 -102 C 430 -94 460 -50 460 0 C 460 50 430 94 350 102 C 300 106 270 92 190 92 C 90 92 30 132 -110 146 C -270 160 -400 130 -400 0 Z";
  return (
    <AbsoluteFill>
      <Snow z={2.6} />
      <Svg>
        <g transform={`translate(960 540) scale(${mix(1.42, 1.56, t / L)}) rotate(-7)`}>
          <path d={sole} fill="rgba(42,62,90,0.42)" transform="translate(26 34)" /><path d={sole} fill="#4A3524" stroke={INK} strokeWidth={9} /><path d={sole} fill="#8A6643" transform="scale(0.93 0.9)" /><path d={sole} fill="none" stroke="#E5CFA6" strokeWidth={4} strokeDasharray="11 9" transform="scale(0.88 0.83)" />
          <path d="M 222 -88 V 88 H 346 Q 426 84 430 0 Q 426 -84 346 -88 Z" fill="#6A4B30" stroke={INK} strokeWidth={6} />
          {P.map(([x, y], i) => {
            const at = a + i * ((L - a - 1.3) / 8), u = interpolate(t, [at, at + 0.22], [0, 1], clamp);
            return u <= 0 ? null : <g key={i} transform={`translate(${x} ${y})`}><circle r={19} fill="#33231A" /><path d={`M -5 -6 L ${74 * u} ${34 * u} L 3 9 Z`} fill="rgba(20,14,8,0.5)" /><g transform={`rotate(${-38 + 300 * (1 - u)}) scale(${u})`}><path d="M -12 0 L 0 -62 L 12 0 Q 0 9 -12 0 Z" fill="#C9D2D8" stroke={INK} strokeWidth={4} strokeLinejoin="round" /><path d="M -9 -13 L 10 -19 M -7 -27 L 7 -32" stroke={INK} strokeWidth={4} /></g></g>;
          })}
        </g>
      </Svg>
    </AbsoluteFill>
  );
};

// ---------- l04, l10: three and three ----------
const BoatOver: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => <g transform={`translate(${x} ${y}) scale(${s})`}><path d="M -180 0 Q -90 -52 0 -52 Q 90 -52 180 0 Q 90 52 0 52 Q -90 52 -180 0 Z" fill="rgba(42,62,90,0.42)" transform="translate(18 20)" /><path d="M -180 0 Q -90 -52 0 -52 Q 90 -52 180 0 Q 90 52 0 52 Q -90 52 -180 0 Z" fill="#E9E4D8" stroke={INK} strokeWidth={5} /><path d="M -176 0 H 176 M -150 -14 Q 0 -44 150 -14 M -150 14 Q 0 44 150 14" stroke={INK} strokeWidth={3} fill="none" opacity={0.6} /></g>;
export const ThreeThree: React.FC<G> = ({ line, say, w }) => {
  const { t, L, sp, r } = useS();
  if (line === "l04") {
    const go = sp(cue(w, "cross", 1.3), L), at = [0.5, cue(w, "worsley", 2.9), cue(w, "crean", 5)], x = (i: number) => mix(900, 1120, go) + i * 100, y = (i: number) => mix(470, 330, go) + (i - 1) * 105;
    return (
      <AbsoluteFill>
        <Snow z={1.5} />
        <Svg>
          {[[1705, 395, 410], [1540, 480, 240], [1860, 470, 260]].map(([X, Y, h], i) => <g key={i} transform={`translate(${X} ${Y})`}><path d={`M 0 ${-h * 0.7} L ${h * 0.7} ${h * 0.5} H 0 Z`} fill="#8296A6" /><path d={`M 0 ${-h * 0.7} L ${-h * 0.7} ${h * 0.5} H 0 Z`} fill="#F3F7FA" /><path d={`M ${-h * 0.7} ${h * 0.5} L 0 ${-h * 0.7} L ${h * 0.7} ${h * 0.5}`} fill="none" stroke={INK} strokeWidth={6} strokeLinejoin="round" /></g>)}
          <BoatOver x={390} y={690} s={1.5} />
          {[0, 1, 2].map((i) => <React.Fragment key={i}><Steps a={[900 + i * 100, 470 + (i - 1) * 105]} b={[1120 + i * 100, 330 + (i - 1) * 105]} u={go} s={1.3} /><Man x={x(i)} y={y(i)} rot={-22} s={1.8} walk={go > 0 && go < 1 ? t * 0.8 : 0} /></React.Fragment>)}
          <Man x={740} y={600} s={1.8} who="mc" rot={-20} /><Man x={760} y={730} s={1.8} rot={-25} /><Man x={670} y={850} s={1.8} rot={-30} />
        </Svg>
        {["SHACKLETON", "WORSLEY", "CREAN"].map((s, i) => label(s, x(i) - 55, y(i) - 34, r(at[i], 0.3), INK, 50, "right"))}
      </AbsoluteFill>
    );
  }
  const [A, Bb] = say.split(" · "), b = cue(w, "shackleton left", 5.2), c = cue(w, "in command", 6.3), u = sp(b - 1.6, c);
  return (
    <AbsoluteFill>
      <Snow z={mix(1.7, 1.5, t / L)} />
      <Svg>
        <g opacity={1 - u}><path d="M 940 440 H 1900" stroke="#6B5232" strokeWidth={9} />{Array.from({ length: 7 }, (_, i) => <Man key={i} x={1000 + i * 130} y={440 + (i % 2 ? 42 : -42)} rot={180} s={1.9} />)}<Steps a={[900, 450]} b={[620, 520]} u={1} s={1.8} /></g>
        <g opacity={u}><BoatOver x={1420} y={470} s={1.9} /><Man x={960} y={370} s={2.2} rot={180} /><Man x={960} y={610} s={2.2} rot={180} /></g>
        <Man x={mix(560, 700, u)} y={mix(530, 490, u)} s={mix(2.3, 3.1, u)} who="mc" rot={180} />
      </Svg>
      <div style={{ opacity: 1 - sp(b - 1, b - 0.4) }}>{label(A, 960, 800, r(cue(w, "refused", 1.5) - 0.1, 0.3), INK, 84)}</div>{label(Bb, 960, 800, r(c, 0.3), RUST, 84)}
    </AbsoluteFill>
  );
};

// ---------- l05 to l08: the letter. Type on plain paper: our graphic, his words ----------
const L6 = ["I am about to try and reach Husvik,", "on the east coast of this island,", "for relief for our party."], L7 = ["I am leaving you in charge", "of this party."];
export const Letter: React.FC<G> = ({ line, w }) => {
  const { t, L, sp, r } = useS();
  const n = ["l05", "l06", "l07", "l08"].indexOf(line), f = n === 2 ? sp(cue(w, "charge", 1.9), cue(w, "party", 2.6) + 0.6) : 0, up = n === 3 ? sp(0.1, cue(w, "harry", 2.3)) : 0;
  const words = (rows: string[], on: boolean, all: boolean) => { let i = 0; return rows.map((s) => <div key={s}>{s.split(" ").map((x) => { const at = on && w[i] ? w[i][1] : 0; i++; return <span key={i} style={{ opacity: all ? 1 : on ? r(at - 0.06, 0.18) : 0 }}>{x} </span>; })}</div>); };
  const z = n === 0 ? mix(0.82, 0.9, t / L) : n === 1 ? mix(0.98, 1.05, t / L) : n === 2 ? mix(1.05, 1.16, t / L) : 1.16, y = n === 0 ? 0 : n === 1 ? -60 : n === 2 ? mix(-170, -250, f) : mix(-250, 290, up);
  return (
    <AbsoluteFill style={{ background: "#2E2318" }}>
      <Svg>{[0, 1, 2, 3].map((i) => <g key={i}><rect x={-20} y={i * 275 - 10} width={1960} height={268} fill={["#6B5136", "#5F472F", "#73583B", "#654C33"][i]} />{[0, 1, 2, 3, 4].map((j) => <path key={j} d={`M -20 ${i * 275 + 28 + j * 48} Q ${400 + random(`c${i}${j}`) * 1000} ${i * 275 + 28 + j * 48 + (random(`d${i}${j}`) - 0.5) * 40} 1940 ${i * 275 + 28 + j * 48}`} fill="none" stroke="#33251A" strokeWidth={3} opacity={0.35} />)}</g>)}</Svg>
      <AbsoluteFill style={{ background: "radial-gradient(70% 75% at 50% 45%, rgba(255,200,120,0.22), rgba(0,0,0,0.62))" }} />
      <AbsoluteFill style={{ transform: `translateY(${y}px) scale(${z})` }}>
        <Paper style={{ left: 310, top: 70, width: 1300, height: 1230, transform: "rotate(-0.8deg)" }}>
          <div style={{ position: "absolute", left: 110, right: 90, top: 80, fontFamily: DATA_FONT, fontWeight: 700, fontSize: 40, letterSpacing: 4, color: SOFT, textAlign: "right", opacity: 1 - f * 0.8 - (n === 3 ? 0.8 : 0) }}>16 MAY 1916</div>
          <div style={{ position: "absolute", left: 110, top: 160, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 90, color: RUST, opacity: n === 3 ? r(cue(w, "harry", 2.3) - 0.25, 0.3) : 0 }}>To H. McNish</div>
          <div style={{ position: "absolute", left: 110, top: 360, fontFamily: DISPLAY_FONT, fontWeight: 600, fontSize: 62, lineHeight: 1.5, color: INK, whiteSpace: "nowrap", opacity: n === 2 ? mix(1, 0.14, f) : n === 3 ? 0.14 : 1 }}>{n === 0 ? <span style={{ opacity: r(cue(w, "a letter", 2.8), 0.3) }}>I</span> : words(L6, true, n > 1)}</div>
          {n > 1 ? <div style={{ position: "absolute", left: 110, top: 720, fontFamily: DISPLAY_FONT, fontWeight: 800, fontSize: 78, lineHeight: 1.35, color: INK, whiteSpace: "nowrap", opacity: n === 3 ? 1 - 0.5 * up : 1 }}>{words(L7, true, n === 3)}</div> : null}
        </Paper>
      </AbsoluteFill>
      <div style={{ ...note, left: "auto", right: 60 }}>Our graphic, his words</div>
    </AbsoluteFill>
  );
};

// ---------- l16, l17: lights ----------
export const TwentyEight: React.FC<G> = ({ w }) => {
  const { t, L, r } = useS();
  const a = cue(w, "came off", 1.7), b = cue(w, "all twentyeight", 3.4);
  return (
    <Dark>
      <Svg>{Array.from({ length: 28 }, (_, i) => { const o = r(0.1 + (i / 27) * (a + 0.9), 0.3), x = 330 + (i % 7) * 210, y = 230 + Math.floor(i / 7) * 135, mc = i === 17; return <g key={i} transform={`translate(${x} ${y}) scale(${mix(1, 1.05, t / L)})`} opacity={o}><circle r={42 + 3 * Math.sin(t * 2.6 + i)} fill={mc ? AMBER : GLOW} opacity={0.2} /><circle r={17} fill={mc ? AMBER : "#FFE7BD"} /></g>; })}</Svg>
      {label("28 OF 28", 960, 810, r(b, 0.35), "#fff", 120)}
    </Dark>
  );
};
export const RossNames: React.FC<G> = ({ w }) => {
  const { t, L, r } = useS();
  const N: [string, number][] = [["Arnold Spencer-Smith", cue(w, "arnold", 2.4)], ["Aeneas Mackintosh", cue(w, "aeneas", 4.3)], ["Victor Hayward", cue(w, "victor", 6.3)]];
  return (
    <Dark>
      <AbsoluteFill style={{ opacity: 0.3 }}><Polar v={{ S: 20, x: 960, y: 500 }} dark /></AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${mix(1, 1.04, t / L)})` }}>{N.map(([s, at], i) => <div key={s} style={{ position: "absolute", left: 440, top: 250 + i * 200, display: "flex", alignItems: "center", gap: 60, opacity: r(at - 0.1, 0.7) }}><div style={{ width: 24, height: 24, borderRadius: 12, background: "#FFE7BD", boxShadow: `0 0 ${36 + 6 * Math.sin(t * 2.4 + i)}px 12px rgba(255,213,143,0.55)` }} /><div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 104, color: "#fff", whiteSpace: "nowrap" }}>{s}</div></div>)}</AbsoluteFill>
    </Dark>
  );
};

// ---------- the medal ----------
const OCT = (r: number) => Array.from({ length: 8 }, (_, i) => `${i ? "L" : "M"}${(Math.cos((i + 0.5) * Math.PI / 4) * r).toFixed(1)} ${(Math.sin((i + 0.5) * Math.PI / 4) * r).toFixed(1)}`).join("") + "Z";
const Silver: React.FC<{ turn: number; shine: number; ribbon?: boolean }> = ({ turn, shine, ribbon = true }) => {   // the Polar Medal: eight sides, silver, white ribbon
  const c = Math.cos(turn), x = Math.abs(c) < 0.06 ? 0.06 : Math.abs(c), id = React.useId();
  return (
    <g>
      <defs><linearGradient id={id + "a"} x1={shine - 0.5} x2={shine + 0.5} y1={0} y2={1}><stop offset="0" stopColor="#6F7A83" /><stop offset="0.45" stopColor="#DDE4E9" /><stop offset="0.55" stopColor="#FFFFFF" /><stop offset="1" stopColor="#77828B" /></linearGradient></defs>
      {ribbon ? <><path d="M -78 -520 H 78 V -262 L 0 -236 L -78 -262 Z" fill="#EDF0F2" /><path d="M -78 -520 H -40 V -249 L -78 -262 Z M 78 -520 H 60 V -256 L 78 -262 Z" fill="#C9D0D6" /><path d="M -64 -252 H 64 V -230 H -64 Z" fill={`url(#${id}a)`} stroke="#39444D" strokeWidth={3} /></> : null}
      <g transform={`scale(${x} 1)`}>
        <path d={OCT(222)} fill="#4E5961" transform={`translate(${Math.sin(turn) * 26} 0)`} /><path d={OCT(222)} fill={`url(#${id}a)`} stroke="#39444D" strokeWidth={4} /><path d={OCT(194)} fill="none" stroke="#5B666F" strokeWidth={5} />
        <g stroke="#4B5660" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round"><path d="M -108 62 Q -92 100 -40 102 H 64 Q 104 98 118 50 Q 20 74 -108 62 Z" fill="#87929B" /><path d="M -58 64 V -74 M 6 66 V -104 M 68 60 V -66 M -96 -36 H -20 M -34 -60 H 46 M -38 -14 H 48 M 36 -30 H 100 M 118 50 L 152 34" /><path d="M -150 126 H 150" /></g>
      </g>
    </g>
  );
};
export const Medal: React.FC<G> = ({ line, say, w }) => {
  const { t, L, sp, r } = useS();
  if (line === "w12") {
    const a = cue(w, "gave out", 5.4), u = sp(0.3, a), c = Math.max(0.05, Math.abs(Math.cos(mix(1.5, 0, u))));
    return (   // we have not seen a free picture of this medal, so it stays a plain disc
      <Dark warm>
        <AbsoluteFill style={{ background: `radial-gradient(760px 760px at 50% 44%, rgba(255,200,110,${0.55 * u}), rgba(255,200,110,0))` }} />
        <Svg><defs><radialGradient id="ir" cx="0.38" cy="0.32" r="0.9"><stop offset="0" stopColor="#FFE9BD" /><stop offset="0.5" stopColor="#E3A247" /><stop offset="1" stopColor="#8A5417" /></radialGradient></defs><g transform={`translate(960 480) scale(${mix(0.95, 1.1, t / L)})`}><g transform={`scale(${c} 1)`}><circle r={232} cx={18 * (1 - c)} fill="#5F390F" /><circle r={232} fill="url(#ir)" stroke="#5F390F" strokeWidth={5} /><circle r={200} fill="none" stroke="#8A5417" strokeWidth={6} /><circle r={188} fill="none" stroke="#FFE9BD" strokeWidth={2} opacity={0.6} /></g></g></Svg>
        {label(say, 960, 850, r(cue(w, "january", 0.7), 0.4), "#fff", 92)}<div style={note}>Our drawing, not the real medal</div>
      </Dark>
    );
  }
  if (line === "w14") return (
    <Dark>
      <Svg><g transform={`translate(960 560) scale(${mix(1.0, 1.08, t / L)})`}>
        <path d="M -430 -330 H 430 V 340 H -430 Z" fill="rgba(0,0,0,0.5)" transform="translate(18 26)" /><path d="M -430 -330 H 430 V 340 H -430 Z" fill="#241F2B" stroke="#4A4356" strokeWidth={10} /><path d="M -380 -280 H 380 V 290 H -380 Z" fill="#33405C" /><path d="M -380 -280 H 380 L 340 -240 H -340 L -340 250 L -380 290 Z" fill="rgba(0,0,0,0.35)" />
        <path d={OCT(246)} fill="rgba(0,0,0,0.4)" transform="translate(10 18)" /><Silver turn={0} shine={mix(-0.2, 1.2, sp(0.2, L))} ribbon={false} />
      </g></Svg>
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(0,0,0,${mix(0.2, 0.72, sp(1.6, L))}), rgba(0,0,0,0.15))` }} />
    </Dark>
  );
  const d9 = line === "d09", at = cue(w, d9 ? "alexander" : "the polar medal", 3);
  return (
    <Dark>
      <Svg><g transform={`translate(${d9 ? 560 : 960} ${d9 ? 560 : 500}) scale(${mix(d9 ? 1.05 : 0.95, d9 ? 1.14 : 1.08, t / L)})`}><Silver turn={d9 ? 0.5 * Math.sin(t * 0.9) : mix(1.35, 0, sp(0, Math.max(1.5, at)))} shine={mix(-0.4, 1.4, (t * 0.28) % 1)} /></g></Svg>
      {d9 ? <div style={{ position: "absolute", left: 960, top: 440, ...reveal(r(at - 0.1, 0.4)) }}><div style={{ fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 100, lineHeight: 1.1, color: "#fff" }}>Dr Alexander<br />Macklin</div></div> : label(say, 960, 850, r(at, 0.4), "#fff", 92)}
    </Dark>
  );
};

// ---------- d03, d04, d05, z05: the list ----------
const Pen: React.FC<{ x: number; y: number; rot: number }> = ({ x, y, rot }) => <g transform={`translate(${x} ${y}) rotate(${rot})`}><path d="M 0 0 L 74 -22 H 520 Q 540 0 520 22 H 74 Z" fill="rgba(0,0,0,0.35)" transform="translate(16 22)" /><path d="M 90 -21 H 520 Q 540 0 520 21 H 90 Z" fill="#1D2A38" stroke={INK} strokeWidth={4} /><path d="M 0 0 L 90 -21 V 21 Z" fill="#C9D2D8" stroke={INK} strokeWidth={4} strokeLinejoin="round" /><path d="M 4 0 H 58" stroke={INK} strokeWidth={3} /><path d="M 120 -13 H 500" stroke="#5F7489" strokeWidth={6} /></g>;
export const List: React.FC<G> = ({ line, w }) => {
  const { t, L, sp, r } = useS();
  if (line === "z05") {
    const q = cue(w, "does he", 4.3);
    return (
      <Dark warm>
        <AbsoluteFill style={{ transform: `scale(${mix(1, 1.07, t / L)})` }}>
          <Paper style={{ left: 330, top: 90, width: 1260, height: 1100 }}>
            <Lines rows={[120, 215, 310]} left={130} width={760} o={0.34} seed="ok" />
            <div style={{ position: "absolute", left: 130, right: 130, top: 520, height: 7, background: INK }} />
            <div style={{ position: "absolute", left: 130, top: 424, width: 9, height: 82, background: RUST, opacity: Math.sin(t * 5) > -0.2 ? 1 : 0.15 }} />
          </Paper>
          <Svg><Pen x={1000} y={700} rot={9} /></Svg>
        </AbsoluteFill>
        <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(8,8,8,0.97) 14%, rgba(8,8,8,0) 44%)", opacity: sp(q - 0.6, q + 0.1) }} />
        <div style={{ position: "absolute", left: 0, width: 1920, top: 850, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 108, color: "#fff", textShadow: "0 4px 30px #000", ...reveal(r(q - 0.05, 0.4)) }}>Does he get the medal?</div>
      </Dark>
    );
  }
  const i = ["d03", "d04", "d05"].indexOf(line), N: [string, number][] = [["JOHN VINCENT", i ? -9 : 0], ["ERNEST HOLNESS", i ? -9 : cue(w, "ernest", 1.4)], ["WILLIAM STEPHENSON", i ? -9 : cue(w, "william", 2.9)], ["HARRY McNISH", i === 0 ? 99 : i === 1 ? cue(w, "harry", 0.4) : -9]];
  const up = i === 2 ? sp(cue(w, "above", 3.7) - 0.4, cue(w, "not", 5.8) - 0.3) : 0, z = i === 0 ? mix(1, 1.05, t / L) : i === 1 ? mix(1.05, 1.16, t / L) : mix(1.16, 1, up), y = mix(-300, 30, up);
  return (
    <Dark warm>
      <AbsoluteFill style={{ transform: `scale(${z}) translateY(${y}px)`, transformOrigin: "50% 60%" }}>
        <Paper style={{ left: 300, top: 60, width: 1320, height: 1400 }}>
          <div style={{ position: "absolute", left: 0, width: "100%", top: 130, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 108, color: INK, opacity: i === 2 ? r(cue(w, "not", 5.8) - 0.15, 0.25) : 0 }}>“<span style={{ color: RUST }}>NOT</span> recommended”</div>
          <div style={{ position: "absolute", left: 130, right: 130, top: 330, height: 5, background: INK, opacity: 0.6 }} />
          {N.map(([s, at], j) => { const n = Math.floor(interpolate(t, [at, at + 0.65], [0, s.length], clamp)); return <div key={s} style={{ position: "absolute", left: 130, top: 420 + j * 135, fontFamily: DATA_FONT, fontWeight: 700, fontSize: 84, letterSpacing: 5, color: j === 3 ? RUST : INK, whiteSpace: "nowrap", opacity: i === 1 && j < 3 ? 0.45 : 1 }}>{s.slice(0, n)}{n > 0 && n < s.length ? <span style={{ opacity: 0.5 }}>|</span> : null}</div>; })}
        </Paper>
      </AbsoluteFill>
      <div style={{ ...note, left: "auto", right: 60 }}>Reconstruction of the list</div>
    </Dark>
  );
};

// ---------- d07, d08: the rope again ----------
export const RopeLate: React.FC<G> = ({ line, say, w }) => {
  const { t, L, sp, r } = useS();
  const d8 = line === "d08", off = d8 ? 1 : sp(cue(w, "the refusal", 2.4) - 0.3, L - 0.4), q = cue(w, "but he threatened", 5), sc = d8 ? sp(0.2, 2.6) : 0, back = d8 ? sp(3.0, q + 1) : 0, z = d8 ? mix(0.95, 1, t / L) : mix(1.0, 1.16, t / L);
  return (
    <AbsoluteFill>
      <Snow z={z * 1.5} />
      <AbsoluteFill style={{ background: `radial-gradient(560px 420px at 1130px 430px, rgba(255,222,150,${0.85 * back}), rgba(24,38,54,${0.42 * (sc * 0.5 + back * 0.5)}) 100%)` }} />
      <Svg>
        <g transform={`translate(960 540) scale(${z}) translate(-960 -540)`}>
          <path d="M 1640 410 Q 1400 404 1180 420 T 180 420" fill="none" stroke="#6B5232" strokeWidth={9} opacity={1 - 0.55 * sc} />
          {d8 ? null : <Boat x={1790} y={410} s={1} />}
          <Steps a={[640, 460]} b={[610, 690]} u={off} s={1.5} />
          {Array.from({ length: 10 }, (_, i) => {
            const hx = 260 + i * 140, hy = 418 + (i % 2 ? 40 : -40); if (i === 3) return null;
            const an = random("sa" + i) * 6.28, far = 170 + random("sb" + i) * 190, sx = hx + Math.cos(an) * far, sy = Math.max(120, Math.min(760, hy + Math.sin(an) * far)), ga = (i / 9) * 6.28, lead = i === 6;
            const gx = lead ? 1130 : 1130 + Math.cos(ga) * 190, gy = lead ? 430 : 430 + Math.sin(ga) * 130, x = mix(mix(hx, sx, sc), gx, back), y = mix(mix(hy, sy, sc), gy, back);
            return <Man key={i} x={x} y={y} s={1.6} rot={back > 0.5 ? (Math.atan2(430 - y, 1130 - x) * 180) / Math.PI : mix(180, 180 + (an * 57 - 180), sc)} walk={(sc > 0 && sc < 1) || (back > 0 && back < 1) ? t : 0} />;
          })}
          <Man x={mix(680, 610, off)} y={mix(458, 700, off)} rot={mix(180, 200, off)} who="mc" s={1.75} walk={off < 1 && off > 0 ? t : 0} />
        </g>
      </Svg>
      {d8 ? <><div style={{ position: "absolute", left: 0, width: 1920, top: 795, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 104, color: INK, textShadow: "0 0 40px #F1F5F8, 0 0 16px #F1F5F8, 0 0 8px #F1F5F8", ...reveal(r(q - 0.05, 0.35)) }}>{say.replace(/^"/, "“").replace(/"$/, "”")}</div><div style={note}>Jonathan Shackleton, a relative</div></> : null}
    </AbsoluteFill>
  );
};

// ---------- r01, r05: the scales. They never settle: the choice is the viewer's ----------
export const Scales: React.FC<G> = ({ line, w }) => {
  const { t, L, sp, r } = useS();
  const r5 = line === "r05", a = r5 ? -1 : cue(w, "one refusal", 2.2), b = r5 ? -1 : cue(w, "everything", 4.5), A = r5 ? 1 : sp(a - 0.3, a + 0.2), ch = r5 ? r(cue(w, "but it may", 2.8), 0.8) : 0;
  const load = r5 ? 1 : interpolate(t, [b - 0.6, L - 0.5], [0, 1], clamp), th = mix(-11 * A, 0, load) + Math.sin(t * 2.1) * (0.5 + 0.9 * load), R = 560, rd = (th * Math.PI) / 180;
  const E = (d: 1 | -1): [number, number] => [960 + d * Math.cos(rd) * R, 250 + d * Math.sin(rd) * R];
  const on = (i: number) => (r5 ? 1 : interpolate(load, [i * 0.18, i * 0.18 + 0.12], [0, 1], clamp));
  const IT: React.ReactNode[] = [
    <g key="w">{[0, 1, 2].map((j) => <rect key={j} x={-180} y={-34 - j * 28} width={120} height={25} fill="#B08B5E" stroke={INK} strokeWidth={4} />)}</g>,
    <path key="b" d="M -50 -10 H 110 Q 156 -30 170 -74 H -70 Q -76 -34 -50 -10 Z M -62 -52 H 160" fill="#E9E4D8" stroke={INK} strokeWidth={5} strokeLinejoin="round" />,
    <path key="d" d="M -74 -82 H 174 L 160 -104 H -60 Z" fill="#CFC5AE" stroke={INK} strokeWidth={5} strokeLinejoin="round" />,
    <g key="s">{[-150, -122, -94].map((x) => <path key={x} d={`M ${x} -98 V -142 M ${x - 9} -144 H ${x + 9}`} stroke={INK} strokeWidth={7} />)}</g>,
    <g key="l" transform="rotate(-5 50 -140)"><rect x={-10} y={-178} width={120} height={72} fill="#FFFDF5" stroke={INK} strokeWidth={5} /><path d="M 8 -156 H 92 M 8 -138 H 78 M 8 -122 H 86" stroke={SOFT} strokeWidth={4} /></g>,
  ];
  const pan = (d: 1 | -1, kids: React.ReactNode) => { const [x, y] = E(d); return <g transform={`translate(${x} ${y})`}><path d="M 0 0 L -215 330 M 0 0 L 215 330" stroke={INK} strokeWidth={4} /><g transform="translate(0 330)">{kids}<path d="M -235 0 H 235 Q 190 62 0 64 Q -190 62 -235 0 Z" fill={INK} /></g></g>; };
  return (
    <AbsoluteFill>
      <Snow z={1.5} />
      <AbsoluteFill style={{ transform: `scale(${mix(1, r5 ? 1.0 : 1.05, t / L)})` }}>
        <Svg>
          <g><path d="M 960 220 V 930 M 800 950 H 1120" stroke={INK} strokeWidth={20} strokeLinecap="round" /></g>
          <path d={`M ${E(-1).join(" ")} L ${E(1).join(" ")}`} stroke={INK} strokeWidth={17} strokeLinecap="round" /><circle cx={960} cy={250} r={27} fill={INK} />
          {pan(-1, <g opacity={Math.min(1, A * 2)} transform={`translate(0 ${-170 * (1 - A)})`}><path d="M -46 0 L -36 -80 H 36 L 46 0 Z" fill={AMBER} stroke={INK} strokeWidth={6} strokeLinejoin="round" /><circle cy={-94} r={17} fill={AMBER} stroke={INK} strokeWidth={6} /></g>)}
          {pan(1, <>{IT.map((x, i) => <g key={i} opacity={on(i)} transform={`translate(0 ${-150 * (1 - on(i))})`}>{x}</g>)}</>)}
          {ch > 0 ? <g opacity={ch} transform="translate(960 940)"><path d="M -116 -84 V 90 M 116 -84 V 90" stroke={INK} strokeWidth={15} /><path d="M -116 -340 H 116 V -120 H -116 Z M -116 -250 H 116 M -140 -120 H 140 V -74 H -140 Z" fill="#F3F7FA" stroke={INK} strokeWidth={13} strokeLinejoin="round" /></g> : null}
        </Svg>
      </AbsoluteFill>
      {r5 ? null : <>{label("ONE REFUSAL", 400, 830, r(a, 0.3), INK, 64)}{label("ALL HE BUILT", 1520, 830, r(b, 0.3), INK, 64)}</>}
    </AbsoluteFill>
  );
};

// ---------- r02, r04: how many weeks ----------
export const Weeks: React.FC<G> = ({ line, say, w }) => {
  const { t, L, sp, r } = useS();
  const box = (x: number, y: number, s: number, fill: string, o: number, key: React.Key) => <g key={key} opacity={o}><rect x={x + 6} y={y + 8} width={s} height={s} rx={8} fill="rgba(42,62,90,0.3)" /><rect x={x} y={y} width={s} height={s} rx={8} fill={fill} stroke={INK} strokeWidth={5} /><path d={`M ${x} ${y + s * 0.26} H ${x + s}`} stroke={INK} strokeWidth={5} /></g>;
  if (line === "r02") {
    const sh = t * 150;
    return (
      <AbsoluteFill>
        <Snow z={1.4} />
        <Svg>
          {Array.from({ length: 20 }, (_, i) => box(60 + i * 236 - sh, 210, 190, i * 236 + 60 - sh < 870 ? "#AEBDCA" : "#F6F9FB", 1, i))}
          <g transform={`translate(960 ${1120}) scale(${mix(1, 1.06, t / L)})`}><path d="M -330 20 Q -330 -290 -120 -330 H 120 Q 330 -290 330 20 Z" fill="#33475A" stroke={INK} strokeWidth={9} /><path d="M -64 -400 H 64 V -310 Q 0 -270 -64 -310 Z" fill="#C79E7E" stroke={INK} strokeWidth={8} /><path d="M -112 -500 Q -120 -640 0 -644 Q 120 -640 112 -500 Q 104 -372 0 -368 Q -104 -372 -112 -500 Z" fill="#4A372B" stroke={INK} strokeWidth={9} /></g>
        </Svg>
        {t > cue(w, "how long", 2.4) - 0.2 ? label("HOW LONG?", 960, 74, r(cue(w, "how long", 2.4) - 0.1, 0.3), INK, 84) : null}
        <div style={note}>Klein & O’Brien, 2016 · 201 people</div>
      </AbsoluteFill>
    );
  }
  const a = cue(w, "for the worse", 0), b = cue(w, "for the better", 2.5), [A, Bb] = say.split(" · "), few = sp(a + 0.2, a + 1.7) * 3, many = interpolate(t, [b + 0.1, L], [0, 19], clamp);
  return (   // the study's exact number of weeks is not drawn: "a few" and "many more"
    <AbsoluteFill>
      <Snow z={1.3} />
      <Svg>
        {Array.from({ length: 3 }, (_, i) => box(130 + i * 122, 330, 100, "#43566A", interpolate(few, [i, i + 0.6], [0, 1], clamp), i))}
        {Array.from({ length: 19 }, (_, i) => box(130 + i * 122, 740, 100, GLOW, interpolate(many, [i, i + 0.7], [0, 1], clamp), i))}
        {few > 2.9 ? <path d="M 520 320 V 440" stroke={RUST} strokeWidth={14} /> : null}
      </Svg>
      {label(A, 130, 222, r(a + 0.1, 0.3), INK, 70, "left")}{label(Bb, 130, 632, r(b, 0.3), INK, 70, "left")}
      <div style={note}>Klein & O’Brien, 2016</div>
    </AbsoluteFill>
  );
};

// ---------- w09, w10: the funeral and the grave ----------
export const Funeral: React.FC<G> = ({ say, w }) => {
  const { t, L, sp, r } = useS();
  const a = cue(w, "a warship", 3.7), b = cue(w, "her sailors", 7.1), s = sp(a - 1, a + 1.6), m = sp(b - 0.6, L), walk = t;
  return (
    <AbsoluteFill style={{ background: "#1C3444" }}>
      <AbsoluteFill style={{ transform: `scale(${mix(1, 1.06, t / L)})` }}>
        <Svg>
          {Array.from({ length: 46 }, (_, i) => { const x = random("fx" + i) * 1920, y = random("fy" + i) * 520; return <path key={i} d={`M ${x} ${y} q 22 -9 44 0 q 22 9 44 0`} fill="none" stroke="#6D8A9C" strokeWidth={4} opacity={0.25 + 0.2 * Math.sin(t * 1.4 + i)} />; })}
          <g transform={`translate(${mix(2500, 1130, s)} 300)`}><path d="M -480 0 Q -380 -62 -140 -66 H 360 Q 420 -56 430 0 Q 420 56 360 66 H -140 Q -380 62 -480 0 Z" fill="rgba(0,0,0,0.4)" transform="translate(20 26)" /><path d="M -480 0 Q -380 -62 -140 -66 H 360 Q 420 -56 430 0 Q 420 56 360 66 H -140 Q -380 62 -480 0 Z" fill="#97A4AE" stroke={INK} strokeWidth={6} />{[-270, -180, 250, 330].map((x) => <g key={x}><circle cx={x} r={29} fill="#6E7D88" stroke={INK} strokeWidth={5} /><path d={`M ${x} 0 h ${x < 0 ? -78 : 78}`} stroke={INK} strokeWidth={9} /></g>)}<rect x={-110} y={-36} width={100} height={72} fill="#C9D2D8" stroke={INK} strokeWidth={5} /><ellipse cx={50} rx={30} ry={24} fill="#4D5B66" stroke={INK} strokeWidth={5} /><ellipse cx={140} rx={30} ry={24} fill="#4D5B66" stroke={INK} strokeWidth={5} /></g>
          <rect x={-60} y={520} width={2040} height={640} fill="#B7B1A2" /><rect x={-60} y={520} width={2040} height={26} fill="#7B7466" /><rect x={-60} y={700} width={2040} height={230} fill="#CFCABC" />
          <g opacity={r(b - 0.8, 0.6)} transform={`translate(${mix(-520, 120, m)} 0)`}>
            {Array.from({ length: 18 }, (_, i) => <g key={i}><Man x={220 + i * 92} y={725} s={1.25} walk={walk * 0.6} /><Man x={220 + i * 92} y={905} s={1.25} walk={walk * 0.6} /></g>)}
            <g transform="translate(990 815)"><path d="M -110 -30 L 60 -44 L 112 -24 V 24 L 60 44 L -110 30 Z" fill="rgba(30,40,54,0.4)" transform="translate(12 14)" /><path d="M -110 -30 L 60 -44 L 112 -24 V 24 L 60 44 L -110 30 Z" fill={AMBER} stroke={INK} strokeWidth={6} strokeLinejoin="round" /></g>
          </g>
        </Svg>
      </AbsoluteFill>
      <div style={{ opacity: 1 - sp(a - 0.4, a + 0.4) }}>{label(say, 960, 560, r(cue(w, "in september", 1.1), 0.4), INK, 88)}</div>
      {label("HMS DUNEDIN", 1130, 400, r(cue(w, "dunedin", 5) - 0.1, 0.4), "#fff", 60)}
    </AbsoluteFill>
  );
};
export const GraveYears: React.FC<G> = ({ w }) => {
  const { t, L, sp } = useS();
  const u = sp(0.2, L - 1.1), y = 1930 + Math.round(29 * u), c = (Math.sin(u * 29 * 0.9) + 1) / 2, col = (A: number[], Z: number[]) => `rgb(${A.map((v, i) => Math.round(mix(v, Z[i], c))).join(",")})`;
  return (
    <AbsoluteFill style={{ background: col([88, 112, 62], [142, 134, 84]) }}>
      <AbsoluteFill style={{ transform: `scale(${mix(1, 1.06, t / L)})` }}>
        <Svg>
          <path d="M 620 400 Q 960 340 1300 400 Q 1350 560 1300 720 Q 960 780 620 720 Q 570 560 620 400 Z" fill="rgba(20,30,14,0.13)" transform="translate(7 9)" /><path d="M 620 400 Q 960 340 1300 400 Q 1350 560 1300 720 Q 960 780 620 720 Q 570 560 620 400 Z" fill={col([108, 134, 76], [160, 150, 98])} />
          {Array.from({ length: 420 }, (_, i) => { const x = random("gx" + i) * 1960 - 20, v = random("gy" + i) * 1110, h = 22 + random("gh" + i) * 30 + 12 * c, q = Math.sin(t * 2 + x * 0.01) * 7; return <path key={i} d={`M ${x - 9} ${v} q ${q - 4} ${-h * 0.6} ${q - 10} ${-h} M ${x} ${v} q ${q} ${-h * 0.7} ${q} ${-h * 1.15} M ${x + 9} ${v} q ${q + 4} ${-h * 0.6} ${q + 10} ${-h}`} fill="none" stroke={i % 3 ? col([58, 84, 40], [112, 104, 58]) : col([136, 164, 92], [188, 176, 116])} strokeWidth={4} />; })}
        </Svg>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, width: 1920, top: 430, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 250, lineHeight: 1, color: "#fff", fontVariantNumeric: "lining-nums tabular-nums", textShadow: "0 6px 44px rgba(0,0,0,0.8), 0 0 14px rgba(0,0,0,0.5)" }}>{y}</div>
    </AbsoluteFill>
  );
};

// ---------- w14: the Rewind, back to the rope ----------
export const Rewind: React.FC<G> = () => {
  const { t, L, frame } = useS();
  const clip = (src: string, from: number) => <ClipVideo src={staticFile(B + src)} trimBefore={from} playbackRate={1} />, still = (C: React.FC<G>, line: string, f: number) => <Freeze frame={f}><C line={line} say="" k={0} w={[]} /></Freeze>;
  const S: React.ReactNode[] = [still(Medal, "d01", 100), still(List, "d05", 220), still(Letter, "l07", 120), clip("flow/AI_17_THE_WAVE.mp4", 60), clip("d3/deck_build.mp4", 90), clip("flow/AI_02_BOOTS_STOP.mp4", 30), clip("flow/AI_01_ROPE_DROPS.mp4", 10)];
  const n = Math.round(13), i = Math.min(6, Math.floor(frame / n)), u = (frame % n) / n, last = i === 6;
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      {S.map((x, j) => <Sequence key={j} from={j * n} durationInFrames={j === 6 ? Math.max(1, Math.round(L * 30) - 6 * n) : n}><AbsoluteFill style={{ transform: last ? `scale(${mix(1.0, 1.06, t / L)})` : `translateX(${mix(-46, 46, u)}px) scale(1.07)`, filter: last ? undefined : "saturate(0.75) contrast(1.08)" }}>{x}</AbsoluteFill></Sequence>)}
      {last ? null : <><AbsoluteFill style={{ background: "repeating-linear-gradient(0deg, rgba(0,0,0,0.22) 0 3px, rgba(0,0,0,0) 3px 8px)" }} /><div style={{ position: "absolute", left: 0, width: 1920, top: (frame * 97) % 1080, height: 46, background: "rgba(255,255,255,0.16)" }} /><Svg><path d="M 210 90 L 130 140 L 210 190 Z M 290 90 L 210 140 L 290 190 Z" fill="#fff" opacity={0.9} /></Svg></>}
    </AbsoluteFill>
  );
};

const pick = (one: React.FC<G>, when: string[], other: React.FC<G>): React.FC<G> => { const P: React.FC<G> = (p) => React.createElement(when.includes(p.line) ? one : other, p); return P; };
export const ALL: Record<string, React.FC<G>> = {
  ...GFX,
  G_DOT_MAP: pick(Island, ["p08"], GFX.G_DOT_MAP), G_ROPE_LINE: pick(RopeLate, ["d07", "d08"], GFX.G_ROPE_LINE),
  G_DRIFT: Drift, G_QUOTE: Quote, G_FOOD: Food, G_TWO_LINES: TwoLines, G_NEW_SHIP: NewShip, G_TOOLS: Tools, G_MARCH: March, G_THREE_TIMES: ThreeTimes, G_DAYS: Days, G_NOTHING: Nothing, G_FORGIVE: Forgive, G_DOGS: Dogs, G_FLOE: Floe, G_SEA_ROUTE: SeaRoute, G_FOUR_TRIES: FourTries, G_ROSS_MAP: RossMap, G_NZ_MAP: NzMap,
  G_SIX_SEATS: SixSeats, G_TWO_REASONS: TwoReasons, G_PARTS: Parts, G_SG_MAP: SgMap, G_BOOT: Boot, G_THREE_THREE: ThreeThree, G_LETTER: Letter, G_28: TwentyEight, G_ROSS_NAMES: RossNames, G_MEDAL: Medal, G_LIST: List, G_SCALES: Scales, G_WEEKS: Weeks, G_FUNERAL: Funeral, G_GRAVE_YEARS: GraveYears, G_REWIND: Rewind,
};
