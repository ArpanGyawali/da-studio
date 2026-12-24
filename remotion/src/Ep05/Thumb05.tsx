import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { DATA_FONT } from "../brand/theme";

// Hindi-text thumbnails: Noto Sans Devanagari Black (the project's Devanagari face, heaviest weight).
const { fontFamily: DEVANAGARI } = loadDevanagari("normal", { weights: ["900"], subsets: ["devanagari", "latin"] });

// Episode 05 thumbnails (1280 x 720 stills), built to the playbook's thumbnail rules 1-11: real or
// clearly illustrative image, 0-4 words with the number, bright, a film grade (teal shadows, warm
// motivated light), vignette, grain, one focal point, never the cost. Three really different ideas
// for Test & Compare:
//   A "22 MINUTES"   the One-Eleven from outside (the creator's own AI plate of the aircraft, no
//                     livery), a small drawn figure lying back on the cockpit roof: no face, no injury.
//   B "0.66 mm"      the real AAIB photograph of the bolt heads (Appendix E, OGL v3.0), huge, a red
//                     ring on the one that was fitted.
//   C "DON'T LET GO" drawn: the empty captain's seat, the open windscreen frame, a steward's back,
//                     arms out through the opening. An AI still may replace the drawn plate later.
// No airline name or logo; nothing is presented as a photograph of the event.

export type Thumb05Props = {
  variant: "outside" | "bolt" | "seat" | "hands" | "plate";
  noRing?: boolean; // A: no ring round the man
  size2?: number; // A: size of the second line (default 0.46 of the first)
  lines: string[];
  plate?: string | null; // file in public/episodes/05/stills/ (A: the aircraft still; C: swaps the drawing for a still)
  pw?: number; // A: plate width on the thumbnail
  px?: number;
  py?: number;
  cue?: { x: number; y: number; rx: number; ry: number }; // A: the ring, in plate pixels
  wordsAt?: [number, number];
  size?: number;
  deva?: boolean; // plate variants: the words are Hindi (Devanagari face, no negative tracking, room for matras)
};

const WHITE = "#F7FAFC";
const YELLOW = "#FFC531";
const S = "episodes/05/stills/";

const Word: React.FC<{ text: string; size: number; color?: string; stroke?: number; spacing?: number; deva?: boolean }> = ({ text, size, color = WHITE, stroke = 3, spacing = -3, deva }) => (
  <div
    lang={deva ? "hi" : undefined}
    style={{
      fontFamily: deva ? DEVANAGARI : DATA_FONT,
      fontWeight: 900,
      fontSize: size,
      // Devanagari: tracking breaks the head line and the conjuncts, and the matras need the full line box
      lineHeight: deva ? 1.22 : 0.9,
      letterSpacing: deva ? 0 : spacing,
      color,
      WebkitTextStroke: `${stroke}px rgba(0,0,0,0.88)`,
      paintOrder: "stroke fill",
      textShadow: "0 7px 0 rgba(0,0,0,0.4), 0 4px 26px rgba(0,0,0,0.65)",
      whiteSpace: "nowrap",
    }}
  >
    {text}
  </div>
);

// Film look: teal in the shadows, a warm key from `sun` (x%, y%), vignette, grain.
const Grade: React.FC<{ sun: [number, number]; warm?: number; teal?: number; vignette?: number }> = ({ sun, warm = 0.7, teal = 0.45, vignette = 0.6 }) => (
  <>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #1d4f63 0%, #14484a 100%)", mixBlendMode: "soft-light", opacity: teal }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 55% 60% at ${sun[0]}% ${sun[1]}%, rgba(255,196,120,${warm}) 0%, rgba(255,160,80,${warm * 0.3}) 45%, rgba(0,0,0,0) 100%)`, mixBlendMode: "screen" }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 70% at ${sun[0]}% ${sun[1]}%, rgba(255,170,90,0.35) 0%, rgba(0,0,0,0) 100%)`, mixBlendMode: "overlay" }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 78% 74% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,8,14,${vignette}) 100%)` }} />
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: 0.32 }}>
      <filter id="t05grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={5} /><feColorMatrix type="saturate" values="0" /></filter>
      <rect width={1280} height={720} filter="url(#t05grain)" />
    </svg>
  </>
);

// ---------------------------------------------------------------------------
// A. Outside. Plate: the creator's approved AI still (flow/stills/CLIP01_still.jpg, 2000 x 1332): the
// aircraft with no livery, a small man in a white shirt out of the front-left windscreen, seen from
// behind, no face. An AI image of a reconstruction: never to be captioned as a photograph of the event.
// `pw`, `px`, `py` place the plate (width and offset in thumbnail px); `cue` is the amber ring, in the
// plate's own pixels.
// ---------------------------------------------------------------------------
const Outside: React.FC<Thumb05Props> = (p) => {
  const pw = p.pw ?? 1800;
  const px = p.px ?? 0;
  const py = p.py ?? -190;
  const k = pw / 2000;
  const cue = p.cue ?? { x: 585, y: 688, rx: 190, ry: 128 };
  const cx = cue.x * k + px;
  const cy = cue.y * k + py;
  const file = staticFile(`${S}${p.plate ?? "T05_one-eleven_still.jpg"}`);
  const img: React.CSSProperties = { position: "absolute", left: px, top: py, width: pw, height: "auto" };
  const spot = `radial-gradient(ellipse ${cue.rx * k * 1.05}px ${cue.ry * k * 1.05}px at ${cx}px ${cy}px, #000 55%, transparent 100%)`;
  return (
    <AbsoluteFill style={{ backgroundColor: "#7C96A8", overflow: "hidden" }}>
      <Img src={file} style={{ ...img, filter: "contrast(1.14) saturate(1.36) brightness(1.03)" }} />
      {/* everything but the man taken down a little; the far fields behind the words a little more */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse ${cue.rx * k * 2.6}px ${cue.ry * k * 2.8}px at ${cx}px ${cy}px, rgba(0,0,0,0) 35%, rgba(4,18,28,0.3) 100%)` }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 46% 40% at 22% 16%, rgba(8,30,44,0.5) 0%, rgba(8,30,44,0.2) 60%, rgba(0,0,0,0) 100%)" }} />
      {/* the man again, brighter and crisper, inside the ring only: a motivated sun kick on the white shirt */}
      <Img src={file} style={{ ...img, filter: "contrast(1.3) saturate(1.3) brightness(1.2)", WebkitMaskImage: spot, maskImage: spot }} />
      <Grade sun={[94, 6]} warm={0.7} teal={0.4} vignette={0.6} />
      {p.noRing ? null : (
        <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
          <ellipse cx={cx} cy={cy} rx={cue.rx * k} ry={cue.ry * k} fill="none" stroke="rgba(0,0,0,0.45)" strokeWidth={11} />
          <ellipse cx={cx} cy={cy} rx={cue.rx * k} ry={cue.ry * k} fill="none" stroke={YELLOW} strokeWidth={6.5} style={{ filter: "drop-shadow(0 0 12px rgba(255,197,49,0.75))" }} />
        </svg>
      )}
      <div style={{ position: "absolute", left: p.wordsAt?.[0] ?? 44, top: p.wordsAt?.[1] ?? 14 }}>
        <Word text={p.lines[0]} size={p.size ?? 236} color={YELLOW} stroke={4} spacing={-7} />
        <div style={{ marginTop: -4 }}><Word text={p.lines[1]} size={p.size2 ?? (p.size ?? 236) * 0.46} spacing={-3} /></div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// B. The bolt (the real AAIB photograph, 883 x 674). Both real heads, enlarged 2.5 times and
// sharpened with an unsharp mask (no detail is invented), graded dark: steel on a deep ground
// instead of the washed primer yellow. No ring and no measuring mark: the photograph shows the
// heads, while 0.66 mm is the difference in the shanks. The cue is a small label on the fitted one.
// ---------------------------------------------------------------------------
const BK = 2.5; // photo px -> thumbnail px
const BX = 640 - 270.5 * BK;
const BY = 452 - 317 * BK;
const Bolt: React.FC<Thumb05Props> = (p) => {
  const fx = 413 * BK + BX;
  const rx = 128 * BK + BX;
  const hy = 317 * BK + BY;
  const fade = "linear-gradient(180deg, transparent 0px, transparent 560px, #000 700px)";
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #0B1622 0%, #14283A 60%, #0E1C2A 100%)", overflow: "hidden" }}>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="b5grade" colorInterpolationFilters="sRGB">
          {/* unsharp mask, then most of the yellow taken out and the contrast raised */}
          <feGaussianBlur in="SourceGraphic" stdDeviation="3.2" result="soft" />
          <feComposite in="SourceGraphic" in2="soft" operator="arithmetic" k1="0" k2="2.1" k3="-1.1" k4="0" result="sharp" />
          <feColorMatrix in="sharp" type="saturate" values="0.22" result="grey" />
          <feComponentTransfer in="grey">
            <feFuncR type="linear" slope="1.4" intercept="-0.3" />
            <feFuncG type="linear" slope="1.4" intercept="-0.28" />
            <feFuncB type="linear" slope="1.45" intercept="-0.24" />
          </feComponentTransfer>
        </filter>
      </svg>
      <Img src={staticFile(`${S}M01_aaib_bolt_heads.jpg`)} style={{ position: "absolute", left: BX, top: BY, width: 883 * BK, height: 674 * BK, filter: "url(#b5grade)", WebkitMaskImage: fade, maskImage: fade }} />
      {/* deep blue in the plate, the heads left bright */}
      <AbsoluteFill style={{ background: `radial-gradient(circle 190px at ${rx}px ${hy}px, rgba(0,0,0,0) 62%, rgba(10,34,58,0.62) 100%), radial-gradient(circle 190px at ${fx}px ${hy}px, rgba(0,0,0,0) 62%, rgba(10,34,58,0.62) 100%)`, mixBlendMode: "multiply", opacity: 0.55 }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #17466B 0%, #0E3350 100%)", mixBlendMode: "soft-light", opacity: 0.8 }} />
      {/* a warm key on the fitted head, a cool one on the right-size head */}
      <AbsoluteFill style={{ background: `radial-gradient(circle 210px at ${fx}px ${hy}px, rgba(255,170,70,0.95) 0%, rgba(255,150,60,0.5) 55%, rgba(0,0,0,0) 100%)`, mixBlendMode: "soft-light" }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle 200px at ${rx}px ${hy}px, rgba(190,220,255,0.26) 0%, rgba(0,0,0,0) 100%)`, mixBlendMode: "screen" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 78% at 50% 55%, rgba(0,0,0,0) 50%, rgba(0,6,12,0.72) 100%)" }} />
      <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: 0.3 }}>
        <filter id="b5grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={9} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width={1280} height={720} filter="url(#b5grain)" />
      </svg>
      <div style={{ position: "absolute", left: 0, right: 0, top: 22, display: "flex", justifyContent: "center", alignItems: "baseline", gap: 24 }}>
        <Word text={p.lines[0]} size={230} stroke={5} spacing={-8} />
        <Word text={p.lines[1]} size={146} stroke={4} spacing={-4} />
      </div>
      {p.lines[2] ? (
        <div style={{ position: "absolute", left: fx - 300, width: 600, top: hy + 138, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 800, fontSize: 46, letterSpacing: 1.5, color: YELLOW, WebkitTextStroke: "2px rgba(0,0,0,0.85)", paintOrder: "stroke fill", textShadow: "0 3px 14px rgba(0,0,0,0.8)", whiteSpace: "nowrap" }}>{p.lines[2]}</div>
      ) : null}
    </AbsoluteFill>
  );
};
// ---------------------------------------------------------------------------
// C. The empty seat (drawn)
// ---------------------------------------------------------------------------
const WIN_L = "M118 118 L604 92 L628 414 L84 436 Z"; // the open frame
const WIN_R = "M676 92 L1162 118 L1196 436 L652 414 Z";
const WIN_SL = "M-10 150 L62 132 L30 442 L-10 452 Z";
const WIN_SR = "M1218 132 L1290 150 L1290 452 L1250 442 Z";
const holes = (() => {
  // bolt holes round the open frame, evenly spaced along its outline
  const c: [number, number][] = [[118, 118], [604, 92], [628, 414], [84, 436]];
  const out: [number, number][] = [];
  for (let i = 0; i < 4; i++) {
    const a = c[i], b = c[(i + 1) % 4];
    const n = Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / 30);
    for (let k = 0; k < n; k++) out.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n]);
  }
  return out;
})();

// PARKED (15 Dec 2026): the drawing below is flat and does not meet the cinematic rule, so C does not ship
// as drawn. When the creator has the AI still for clip 05 (empty seat) or clip 07 (hands on the ankles),
// put it in public/episodes/05/stills/ and pass its file name as `plate`: SeatPlate is used instead.
const SeatPlate: React.FC<Thumb05Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#0B1118", overflow: "hidden" }}>
    <Img src={staticFile(`${S}${p.plate}`)} style={{ position: "absolute", left: p.px ?? 0, top: p.py ?? 0, width: p.pw ?? 1280, height: p.pw ? "auto" : 720, objectFit: "cover", filter: "contrast(1.14) saturate(1.3) brightness(1.06)" }} />
    <Grade sun={[86, 30]} warm={0.6} teal={0.42} vignette={0.6} />
    <div style={{ position: "absolute", right: p.wordsAt ? undefined : 46, bottom: p.wordsAt ? undefined : 30, left: p.wordsAt?.[0], top: p.wordsAt?.[1], display: "flex", flexDirection: "column", alignItems: p.wordsAt ? "flex-start" : "flex-end" }}>
      <Word text={p.lines[0]} size={128} stroke={4} spacing={-4} />
      <Word text={p.lines[1]} size={156} color={YELLOW} stroke={4} spacing={-5} />
    </div>
  </AbsoluteFill>
);

const Seat: React.FC<Thumb05Props> = (p) => (
  <AbsoluteFill style={{ background: "linear-gradient(180deg, #2B74C2 0%, #5FA6E2 30%, #BFE0F5 52%, #FFE7BE 64%)", overflow: "hidden" }}>
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
      <defs>
        <filter id="c5cloud" x="-20%" y="-40%" width="140%" height="180%">
          <feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves={4} seed={11} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale={70} xChannelSelector="R" yChannelSelector="G" result="d" />
          <feGaussianBlur in="d" stdDeviation="9" />
        </filter>
        <filter id="c5soft"><feGaussianBlur stdDeviation="1.4" /></filter>
        <filter id="c5blur"><feGaussianBlur stdDeviation="5" /></filter>
        <filter id="c5fleece" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves={3} seed={3} result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.25  0 0 0 0 0.22  0 0 0 0 0.18  0 0 0 1.1 -0.35" />
          <feComposite in2="SourceGraphic" operator="in" />
        </filter>
        <linearGradient id="c5metal" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#2A333D" />
          <stop offset="60%" stopColor="#141A20" />
          <stop offset="100%" stopColor="#07090C" />
        </linearGradient>
        <linearGradient id="c5panel" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#3A4551" />
          <stop offset="18%" stopColor="#1B222A" />
          <stop offset="100%" stopColor="#090C10" />
        </linearGradient>
        <linearGradient id="c5glass" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#FFFFFF" stopOpacity="0.5" />
          <stop offset="40%" stopColor="#CFE6F5" stopOpacity="0.12" />
          <stop offset="100%" stopColor="#9FC3E0" stopOpacity="0.3" />
        </linearGradient>
        <linearGradient id="c5fleeceG" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#8E8672" />
          <stop offset="45%" stopColor="#D8D0BC" />
          <stop offset="100%" stopColor="#F3EBD6" />
        </linearGradient>
        <linearGradient id="c5shirt" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#AEB9C6" />
          <stop offset="55%" stopColor="#F4F6F8" />
          <stop offset="100%" stopColor="#FFF1D6" />
        </linearGradient>
        <linearGradient id="c5vest" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#0B111C" />
          <stop offset="70%" stopColor="#1C2A44" />
          <stop offset="100%" stopColor="#3C4F74" />
        </linearGradient>
        <radialGradient id="c5gauge" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#2B3742" />
          <stop offset="100%" stopColor="#06080B" />
        </radialGradient>
      </defs>

      {/* cloud deck outside, lit warm from the right */}
      <g filter="url(#c5cloud)">
        {[[140, 400, 260, 60], [470, 372, 300, 70], [820, 392, 320, 64], [1130, 372, 260, 70], [300, 300, 190, 36], [960, 286, 230, 40], [640, 440, 700, 50]].map(([cx, cy, rx, ry], i) => (
          <ellipse key={i} cx={cx} cy={cy} rx={rx} ry={ry} fill={i > 3 && i < 6 ? "#F4FAFF" : "#FFFFFF"} opacity={i > 3 && i < 6 ? 0.8 : 1} />
        ))}
      </g>
      <ellipse cx={1130} cy={340} rx={240} ry={110} fill="#FFE2B4" opacity={0.3} filter="url(#c5blur)" />

      {/* his forearms, outside: they go up over the top of the frame and out of sight */}
      <g filter="url(#c5soft)">
        <path d="M486 318 L404 60" stroke="url(#c5shirt)" strokeWidth={40} strokeLinecap="round" />
        <path d="M612 296 L506 50" stroke="url(#c5shirt)" strokeWidth={42} strokeLinecap="round" />
        <path d="M470 306 L394 70 M596 290 L494 56" stroke="#7F8C9C" strokeWidth={7} strokeLinecap="round" opacity={0.7} />
      </g>

      {/* the right windscreen still has its glass */}
      <path d={WIN_R} fill="url(#c5glass)" />
      <path d="M700 110 L900 120 L760 400 L668 396 Z" fill="#FFFFFF" opacity={0.13} />

      {/* the flight deck structure, with the windows cut out of it */}
      <path d={`M0 0 H1280 V720 H0 Z ${WIN_L} ${WIN_R} ${WIN_SL} ${WIN_SR}`} fill="url(#c5metal)" fillRule="evenodd" />
      {/* the bare seat of the missing windscreen, with its empty bolt holes */}
      <path d={WIN_L} fill="none" stroke="#9AA4AE" strokeWidth={15} strokeLinejoin="round" />
      <path d={WIN_L} fill="none" stroke="#E8D9B8" strokeWidth={3} strokeLinejoin="round" opacity={0.9} />
      {holes.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={3.6} fill="#05070A" />)}
      <path d={WIN_R} fill="none" stroke="#2F3944" strokeWidth={12} strokeLinejoin="round" />
      {/* warm rim light on the posts */}
      <path d="M652 414 L676 92 M1250 442 L1218 132 M84 436 L118 118" stroke="#FFC98A" strokeWidth={3} opacity={0.75} fill="none" />
      {/* overhead panel */}
      {Array.from({ length: 26 }, (_, i) => (
        <rect key={i} x={250 + i * 30} y={i % 2 ? 30 : 52} width={12} height={7} rx={2} fill={i % 5 === 0 ? "#FFB84A" : i % 3 === 0 ? "#DDE7F0" : "#3A4652"} opacity={0.9} />
      ))}

      {/* glareshield and instrument panel */}
      <path d="M0 452 C300 424 980 424 1280 452 V720 H0 Z" fill="url(#c5panel)" />
      <path d="M0 452 C300 424 980 424 1280 452" fill="none" stroke="#FFD9A8" strokeWidth={3} opacity={0.7} />
      {[[150, 540, 40], [250, 548, 46], [356, 540, 40], [150, 640, 34], [250, 652, 38], [356, 640, 34]].map(([cx, cy, r], i) => (
        <g key={i}>
          <circle cx={cx} cy={cy} r={r} fill="url(#c5gauge)" stroke="#55626F" strokeWidth={3} />
          {i === 1 ? (
            <>
              <path d={`M${cx - r + 4} ${cy} A${r - 4} ${r - 4} 0 0 1 ${cx + r - 4} ${cy} Z`} fill="#3F86C9" />
              <path d={`M${cx - r + 4} ${cy} A${r - 4} ${r - 4} 0 0 0 ${cx + r - 4} ${cy} Z`} fill="#7A5230" />
              <line x1={cx - r + 4} y1={cy} x2={cx + r - 4} y2={cy} stroke="#FFFFFF" strokeWidth={2} />
            </>
          ) : (
            <line x1={cx} y1={cy} x2={cx + r * 0.6 * Math.cos(i * 1.7)} y2={cy + r * 0.6 * Math.sin(i * 1.7)} stroke="#E8EEF4" strokeWidth={3} strokeLinecap="round" />
          )}
        </g>
      ))}

      {/* papers going out through the frame */}
      {[[250, 250, 34, -24], [372, 190, 26, 18], [196, 332, 22, 40], [530, 236, 20, -50], [310, 372, 18, 12]].map(([x, y, s, r], i) => (
        <path key={i} d={`M${x} ${y} l${s} ${-s * 0.25} l${s * 0.2} ${s * 0.7} l${-s} ${s * 0.25} Z`} fill="#FFFFFF" opacity={0.92} transform={`rotate(${r} ${x} ${y})`} filter="url(#c5soft)" />
      ))}

      {/* the captain's seat: empty, sheepskin cover, the harness blown up toward the opening */}
      <g>
        <path d="M228 470 C232 370 262 270 330 214" stroke="#161D26" strokeWidth={12} fill="none" strokeLinecap="round" />
        <path d="M356 462 C368 390 396 310 448 250" stroke="#202A36" strokeWidth={12} fill="none" strokeLinecap="round" />
        <rect x={322} y={194} width={22} height={28} rx={4} fill="#C9D1D9" transform="rotate(50 333 208)" />
        <rect x={440} y={230} width={22} height={28} rx={4} fill="#AEB8C2" transform="rotate(42 451 244)" />
        <path d="M150 720 C150 560 168 470 214 446 C250 428 336 428 372 446 C420 470 438 560 440 720 Z" fill="url(#c5fleeceG)" />
        <path d="M150 720 C150 560 168 470 214 446 C250 428 336 428 372 446 C420 470 438 560 440 720 Z" fill="#000" filter="url(#c5fleece)" opacity={0.55} />
        <path d="M232 448 C232 404 252 386 294 386 C336 386 356 404 356 448 C330 438 258 438 232 448 Z" fill="#2A323C" stroke="#59646F" strokeWidth={3} />
        <path d="M372 446 C420 470 438 560 440 720" fill="none" stroke="#FFE9C4" strokeWidth={4} opacity={0.85} />
        {[226, 294, 362].map((x) => <path key={x} d={`M${x} 470 C${x - 6} 560 ${x - 8} 640 ${x - 8} 720`} fill="none" stroke="#6E6654" strokeWidth={3} opacity={0.55} />)}
        <path d="M170 600 C250 586 340 586 430 600" fill="none" stroke="#6E6654" strokeWidth={3} opacity={0.5} />
      </g>

      {/* the steward, from behind: kneeling by the seat, both arms out through the opening */}
      <g filter="url(#c5soft)">
        {/* upper arms (inside), meeting the forearms in the opening */}
        <path d="M590 430 L486 318" stroke="url(#c5shirt)" strokeWidth={50} strokeLinecap="round" />
        <path d="M742 408 L612 296" stroke="url(#c5shirt)" strokeWidth={52} strokeLinecap="round" />
        {/* back: waistcoat over a white shirt */}
        <path d="M572 446 C600 404 704 384 762 404 C812 470 860 600 884 720 L640 720 C628 620 600 520 572 446 Z" fill="url(#c5vest)" />
        <path d="M572 446 C600 404 704 384 762 404" fill="none" stroke="#F4F6F8" strokeWidth={14} strokeLinecap="round" />
        <path d="M762 404 C812 470 860 600 884 720" fill="none" stroke="#FFD9A8" strokeWidth={4} opacity={0.8} />
        <path d="M690 420 C720 520 752 620 764 720" fill="none" stroke="#0A0F18" strokeWidth={3} opacity={0.6} />
        {/* neck and the back of the head: hair, no face */}
        <path d="M640 404 L650 360 L700 356 L706 398 Z" fill="#C79A78" />
        <ellipse cx={664} cy={326} rx={50} ry={58} fill="#2B2018" transform="rotate(-18 664 326)" />
        <path d="M704 300 C716 326 712 356 700 372" fill="none" stroke="#8A6B50" strokeWidth={5} opacity={0.8} strokeLinecap="round" />
      </g>
      {/* cold mist in the cabin air */}
      <rect x={0} y={90} width={1280} height={380} fill="#EAF4FB" opacity={0.1} />
    </svg>
    <Grade sun={[86, 44]} warm={0.6} teal={0.42} vignette={0.62} />
    <div style={{ position: "absolute", right: 46, bottom: 30, textAlign: "right", display: "flex", flexDirection: "column", alignItems: "flex-end" }}>
      <Word text={p.lines[0]} size={128} stroke={4} spacing={-4} />
      <Word text={p.lines[1]} size={156} color={YELLOW} stroke={4} spacing={-5} />
    </div>
  </AbsoluteFill>
);

// ---------------------------------------------------------------------------
// C (v2). The hands. Plate: the creator's AI still of two hands locked on two ankles, the open
// windscreen behind (flow/stills/Gemini_…7s7z, 2720 x 1530; CLIP_REVIEW.md: best thumbnail plate).
// No face. `crop` is the 16:9 window in plate pixels (after the mirror when `flip`); `glow` puts a warm
// rim on the knuckles and `sky` blows out the windscreen, both in thumbnail pixels.
// ---------------------------------------------------------------------------
export type HandsProps = {
  crop: { x: number; y: number; w: number };
  flip?: boolean;
  glow: number[][]; // [x, y, radius] each
  sky: number[]; // x, y, rx, ry
  words: { x: number; y: number; align: "left" | "right"; size: number; inline?: boolean };
  tag?: { text: string; x: number; y: number } | null;
};
const Hands: React.FC<Thumb05Props & { hands: HandsProps }> = (p) => {
  const h = p.hands;
  const s = 1280 / h.crop.w;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05080C", overflow: "hidden" }}>
      <Img
        src={staticFile(`${S}${p.plate ?? "T05_hands_ankles_still.jpg"}`)}
        style={{ position: "absolute", left: -h.crop.x * s, top: -h.crop.y * s, width: 2720 * s, height: 1530 * s, transform: h.flip ? "scaleX(-1)" : undefined, filter: "contrast(1.32) saturate(1.12) brightness(0.98)" }}
      />
      {/* the windscreen: blinding sky */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse ${h.sky[2]}px ${h.sky[3]}px at ${h.sky[0]}px ${h.sky[1]}px, rgba(255,250,238,0.95) 0%, rgba(255,236,205,0.55) 45%, rgba(0,0,0,0) 100%)`, mixBlendMode: "screen" }} />
      {/* teal shadows, deep contrast */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #123a4c 0%, #0b2a36 100%)", mixBlendMode: "soft-light", opacity: 0.75 }} />
      {/* warm rim light on the knuckles, from the open window */}
      {h.glow.map(([x, y, r], i) => (
        <AbsoluteFill key={i} style={{ background: `radial-gradient(circle ${r}px at ${x}px ${y}px, rgba(255,170,80,0.85) 0%, rgba(255,150,70,0.35) 55%, rgba(0,0,0,0) 100%)`, mixBlendMode: "overlay" }} />
      ))}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 74% 70% at 46% 46%, rgba(0,0,0,0) 48%, rgba(0,5,10,0.78) 100%)" }} />
      <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: 0.34 }}>
        <filter id="h5grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={7} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width={1280} height={720} filter="url(#h5grain)" />
      </svg>
      <div style={{ position: "absolute", left: h.words.align === "left" ? h.words.x : undefined, right: h.words.align === "right" ? 1280 - h.words.x : undefined, top: h.words.y, display: "flex", flexDirection: h.words.inline ? "row" : "column", alignItems: h.words.inline ? "baseline" : h.words.align === "left" ? "flex-start" : "flex-end", gap: h.words.inline ? h.words.size * 0.28 : 0 }}>
        <Word text={p.lines[0]} size={h.words.size} stroke={5} spacing={-5} />
        <div style={{ marginTop: h.words.inline ? 0 : -6 }}><Word text={p.lines[1]} size={h.words.size * (h.words.inline ? 1 : 1.18)} color={YELLOW} stroke={5} spacing={-6} /></div>
      </div>
      {h.tag ? (
        <div style={{ position: "absolute", left: h.tag.x, top: h.tag.y, padding: "6px 14px", background: "rgba(8,10,14,0.78)", border: `3px solid ${YELLOW}`, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 40, letterSpacing: 2, color: YELLOW }}>{h.tag.text}</div>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// D / E. The creator's two close plates (flow/stills/THUMB_inside_window.jpg 1672x941, THUMB_outside_close.jpg
// 2000x1125). One general treatment: crop, contrast, a cold/warm split, a shade where the type goes, vignette, grain.
// `warm` lifts skin and shirt (overlay glows, thumbnail px); `shade` darkens the type area; type never over the man.
// ---------------------------------------------------------------------------
export type PlateProps = {
  file: string;
  size: [number, number];
  crop: { x: number; y: number; w: number };
  filter: string;
  cold: number; // opacity of the teal soft-light
  warm: number[][]; // [x, y, r]
  shade: string | null; // a CSS background darkening the type area
  vignette: string;
  words: { x: number; y: number; align: "left" | "right"; size: number; lines: number } | null;
  tag?: { text: string; x: number; y: number; size?: number } | null;
};
const Plate: React.FC<Thumb05Props & { plateProps: PlateProps }> = (p) => {
  const q = p.plateProps;
  const s = 1280 / q.crop.w;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05080C", overflow: "hidden" }}>
      <Img src={staticFile(`${S}${q.file}`)} style={{ position: "absolute", left: -q.crop.x * s, top: -q.crop.y * s, width: q.size[0] * s, height: q.size[1] * s, filter: q.filter }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #0e3a52 0%, #0a2633 100%)", mixBlendMode: "soft-light", opacity: q.cold }} />
      {q.warm.map(([x, y, r], i) => (
        <AbsoluteFill key={i} style={{ background: `radial-gradient(circle ${r}px at ${x}px ${y}px, rgba(255,168,92,0.8) 0%, rgba(255,150,80,0.3) 55%, rgba(0,0,0,0) 100%)`, mixBlendMode: "overlay" }} />
      ))}
      {q.shade ? <AbsoluteFill style={{ background: q.shade }} /> : null}
      <AbsoluteFill style={{ background: q.vignette }} />
      <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: 0.3 }}>
        <filter id="p5grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={11} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width={1280} height={720} filter="url(#p5grain)" />
      </svg>
      {q.words ? (
        <div style={{ position: "absolute", left: q.words.align === "left" ? q.words.x : undefined, right: q.words.align === "right" ? 1280 - q.words.x : undefined, top: q.words.y, display: "flex", flexDirection: "column", alignItems: q.words.align === "left" ? "flex-start" : "flex-end" }}>
          <Word text={p.lines[0]} size={q.words.size} color={q.words.lines === 1 ? YELLOW : WHITE} stroke={5} spacing={-5} deva={p.deva} />
          {q.words.lines > 1 ? <div style={{ marginTop: p.deva ? -q.words.size * 0.2 : -8 }}><Word text={p.lines[1]} size={q.words.size * 1.12} color={YELLOW} stroke={5} spacing={-6} deva={p.deva} /></div> : null}
        </div>
      ) : null}
      {q.tag ? (
        <div style={{ position: "absolute", left: q.tag.x, top: q.tag.y, padding: "6px 14px", background: "rgba(8,10,14,0.78)", border: `3px solid ${YELLOW}`, fontFamily: DATA_FONT, fontWeight: 800, fontSize: q.tag.size ?? 40, letterSpacing: 2, color: YELLOW }}>{q.tag.text}</div>
      ) : null}
    </AbsoluteFill>
  );
};

export const Thumb05: React.FC<Thumb05Props & { hands?: HandsProps; plateProps?: PlateProps }> = (p) =>
  p.variant === "plate" && p.plateProps ? <Plate {...p} plateProps={p.plateProps} /> : p.variant === "hands" && p.hands ? <Hands {...p} hands={p.hands} /> : p.variant === "outside" ? <Outside {...p} /> : p.variant === "bolt" ? <Bolt {...p} /> : p.plate ? <SeatPlate {...p} /> : <Seat {...p} />;
