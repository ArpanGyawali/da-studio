import { loadFont } from "@remotion/google-fonts/Inter";
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { z } from "zod";
import { COLORS } from "../brand/theme";

// Thumbnails v3 (episode 01): bold story graphics on the creator's Gemini stills.
//   Long (1280x720):  A "70 MIN" clock-wedge reveal, B "WAIT FOR HIM?" survey scale, C "TOO LATE" mission clock.
//   Shorts (1080x1920): ① rule (wedge / fusion), ② tanks, ③ left for dead, ④ Lopsang.
// Raster effects that must sit exactly on a photographed surface (the watch dial) are made by
// episodes/01-everest-1996/publish/make_thumbs_v3_fx.py into public/episodes/01/thumbs/v3fx/.
// Rules: no names or roles on any figure; never cover a figure with text; keep the bottom-right
// corner of long thumbnails clear for the duration stamp.

const { fontFamily: INTER } = loadFont("normal", {
  weights: ["600", "800", "900"],
  subsets: ["latin"],
});

const RED = "#FF4A3D";
const STAMP_RED = "#FF1A1A"; // brighter, more saturated red for the ② EMPTY stamp
const CYAN = "#22D8FF"; // ② radio waveform (contrasts with the dark sky and the amber title)
const AMBER = COLORS.amber;
const WHITE = "#FFFFFF";
const INK = "rgba(4,6,12,0.96)";
const SHADOW = "0 6px 24px rgba(0,0,0,0.85), 0 2px 6px rgba(0,0,0,0.9)";
const pic = (f: string) => staticFile(`episodes/01/thumbs/${f}`);

// ---------------------------------------------------------------------------- shared pieces

const Pic: React.FC<{
  src: string;
  left: number;
  top: number;
  width: number;
  height: number;
  filter?: string;
  style?: React.CSSProperties;
}> = ({ src, left, top, width, height, filter, style }) => (
  <Img
    src={pic(src)}
    style={{ position: "absolute", left, top, width, height, filter, ...style }}
  />
);

const Svg: React.FC<{ w: number; h: number; children: React.ReactNode }> = ({ w, h, children }) => (
  <svg
    viewBox={`0 0 ${w} ${h}`}
    style={{ position: "absolute", left: 0, top: 0, width: w, height: h, overflow: "visible" }}
  >
    {children}
  </svg>
);

// Film grain + vignette: depth without a plate.
const Finish: React.FC<{ w: number; h: number; vignette?: number; grain?: number }> = ({
  w,
  h,
  vignette = 0.5,
  grain = 0.1,
}) => (
  <>
    <AbsoluteFill
      style={{
        background: `radial-gradient(ellipse 78% 74% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,${vignette}) 100%)`,
      }}
    />
    <svg
      viewBox={`0 0 ${w} ${h}`}
      style={{ position: "absolute", left: 0, top: 0, width: w, height: h, mixBlendMode: "overlay", opacity: grain }}
    >
      <filter id="grain">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width={w} height={h} filter="url(#grain)" />
    </svg>
  </>
);

type Word = { t: string; size: number; color?: string; gap?: number; track?: number; weight?: number };
const Words: React.FC<{ lines: Word[]; style: React.CSSProperties; align?: "left" | "center" | "right" }> = ({
  lines,
  style,
  align = "left",
}) => (
  <div style={{ position: "absolute", textAlign: align, ...style }}>
    {lines.map((l, i) => (
      <div
        key={i}
        style={{
          fontFamily: INTER,
          fontWeight: l.weight ?? 900,
          fontSize: l.size,
          lineHeight: 0.92,
          letterSpacing: l.track ?? -l.size * 0.025,
          color: l.color ?? WHITE,
          whiteSpace: "nowrap",
          marginTop: l.gap ?? 0,
          WebkitTextStroke: `${Math.max(5, Math.round(l.size * 0.09))}px ${INK}`,
          paintOrder: "stroke fill",
          textShadow: SHADOW,
        }}
      >
        {l.t}
      </div>
    ))}
  </div>
);

// Small spaced kicker with an amber bar: "EVEREST 1996".
const Kicker: React.FC<{ size: number; style: React.CSSProperties; center?: boolean }> = ({
  size,
  style,
  center,
}) => (
  <div
    style={{
      position: "absolute",
      display: "flex",
      alignItems: "center",
      justifyContent: center ? "center" : "flex-start",
      gap: size * 0.45,
      ...style,
    }}
  >
    <div style={{ width: size * 0.32, height: size * 0.9, background: AMBER, boxShadow: SHADOW }} />
    <div
      style={{
        fontFamily: INTER,
        fontWeight: 900,
        fontSize: size,
        letterSpacing: size * 0.16,
        color: WHITE,
        WebkitTextStroke: `${Math.max(4, Math.round(size * 0.14))}px ${INK}`,
        paintOrder: "stroke fill",
        textShadow: SHADOW,
        whiteSpace: "nowrap",
      }}
    >
      EVEREST 1996
    </div>
  </div>
);

const Chip: React.FC<{ text: string; size: number; style: React.CSSProperties; color?: string }> = ({
  text,
  size,
  style,
  color = WHITE,
}) => (
  <div
    style={{
      position: "absolute",
      fontFamily: INTER,
      fontWeight: 800,
      fontSize: size,
      color,
      background: "rgba(6,10,18,0.92)",
      padding: `${size * 0.22}px ${size * 0.5}px`,
      borderRadius: size * 0.18,
      letterSpacing: size * 0.01,
      whiteSpace: "nowrap",
      boxShadow: "0 6px 20px rgba(0,0,0,0.5)",
      ...style,
    }}
  >
    {text}
  </div>
);

const SvgText: React.FC<{
  x: number;
  y: number;
  size: number;
  fill: string;
  text: string;
  anchor?: "start" | "middle" | "end";
  track?: number;
  rotate?: number;
  weight?: number;
}> = ({ x, y, size, fill, text, anchor = "start", track = 0.08, rotate = 0, weight = 900 }) => (
  <text
    x={x}
    y={y}
    fontFamily={INTER}
    fontWeight={weight}
    fontSize={size}
    letterSpacing={size * track}
    fill={fill}
    stroke={INK}
    strokeWidth={size * 0.2}
    paintOrder="stroke"
    strokeLinejoin="round"
    textAnchor={anchor}
    transform={rotate ? `rotate(${rotate} ${x} ${y})` : undefined}
  >
    {text}
  </text>
);

// SVG glow filter (id-scoped per use).
const Glow: React.FC<{ id: string; sd: number }> = ({ id, sd }) => (
  <filter id={id} filterUnits="userSpaceOnUse" x={-200} y={-200} width={2400} height={2400}>
    <feGaussianBlur stdDeviation={sd} result="b" />
    <feMerge>
      <feMergeNode in="b" />
      <feMergeNode in="b" />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>
);

// polar helpers: deg clockwise from 12 o'clock
const pol = (cx: number, cy: number, deg: number, r: number): [number, number] => {
  const a = (deg * Math.PI) / 180;
  return [cx + Math.sin(a) * r, cy - Math.cos(a) * r];
};
const pt = (p: [number, number]) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`;
const wedgePath = (cx: number, cy: number, r: number, a0: number, a1: number) =>
  `M${cx} ${cy} L${pt(pol(cx, cy, a0, r))} A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${pt(pol(cx, cy, a1, r))} Z`;

// ---------------------------------------------------------------------------- long, 1280x720

export const longThumbV3Schema = z.object({
  variant: z.enum(["seventy", "wait", "toolate"]),
});

// Both Gemini stills are pixel-registered (same composition, verified: edge NCC peaks at scale 1.000,
// offset 0,0 px; red/cyan overlay of the climber, summit and ridge shows no fringing), so they share
// one placement. Source 2752x1536 drawn at 0.5 -> 1376x768.
const AL = { left: -96, top: -24, width: 1376, height: 768 };
// A: clock centre and radius in output px (sky right of the summit, clear of the climber's figure).
const CK = { cx: 425, cy: 345, r: 318 };
const A_FROM = 30; // 1 o'clock
const A_TO = 65; // hour hand at 2:10
// Split seam from (740,0) to (600,720): normal 101 deg, seam at 52.1 % of the 1394 px gradient line,
// feathered +-5 % (~70 px) so there is no hard line.
const SPLIT_MASK = "linear-gradient(101deg, rgba(0,0,0,0) 47.1%, rgba(0,0,0,1) 57.1%)";

const Seventy: React.FC = () => {
  const { cx, cy, r } = CK;
  const wedge = wedgePath(cx, cy, r, A_FROM, A_TO);
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic src="climber_calm.jpg" {...AL} filter="contrast(1.06) saturate(1.05) brightness(0.96)" />
      {/* split: the right half is the same summit in the storm (storm_climber.jpg mirrored, so its cloud
          mass and peak sit on the right and the two peaks face each other). Feathered diagonal seam from
          (740,0) to (600,720), just right of the clock's wedge: the clock face, the calm summit and its
          climber stay calm, except the wedge. */}
      <div style={{ position: "absolute", inset: 0, WebkitMaskImage: SPLIT_MASK, maskImage: SPLIT_MASK }}>
        <Pic
          src="storm_climber.jpg"
          {...AL}
          left={1280 - AL.left - AL.width}
          filter="contrast(1.25) brightness(1.0) saturate(0.85)"
          style={{ transform: "scaleX(-1)" }}
        />
      </div>
      {/* darken toward the text column */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(6,10,18,0) 50%, rgba(6,10,18,0.3) 70%, rgba(6,10,18,0.55) 100%)",
        }}
      />
      {/* the storm, 70 minutes later, through the wedge */}
      <div style={{ position: "absolute", inset: 0, clipPath: `path('${wedge}')` }}>
        <Pic src="storm_climber.jpg" {...AL} filter="contrast(1.45) brightness(1.15) saturate(0.8)" />
        <AbsoluteFill style={{ background: `radial-gradient(circle ${r}px at ${cx}px ${cy}px, rgba(255,60,40,0.1) 30%, rgba(255,60,40,0.34) 100%)` }} />
      </div>
      <Svg w={1280} h={720}>
        <defs>
          <Glow id="ga" sd={5} />
          <Glow id="gr" sd={7} />
          <radialGradient id="face" cx={cx} cy={cy} r={r} gradientUnits="userSpaceOnUse">
            <stop offset="0.6" stopColor="#000" stopOpacity={0} />
            <stop offset="1" stopColor="#020610" stopOpacity={0.22} />
          </radialGradient>
        </defs>
        <circle cx={cx} cy={cy} r={r} fill="url(#face)" />
        {/* ring + minute ticks + hour ticks */}
        <circle cx={cx} cy={cy} r={r} fill="none" stroke={INK} strokeOpacity={0.35} strokeWidth={9} />
        <circle cx={cx} cy={cy} r={r} fill="none" stroke={WHITE} strokeOpacity={0.85} strokeWidth={3.5} />
        {new Array(60).fill(0).map((_, i) =>
          i % 5 ? (
            <path
              key={i}
              d={`M${pt(pol(cx, cy, i * 6, r - 9))} L${pt(pol(cx, cy, i * 6, r))}`}
              stroke={WHITE}
              strokeOpacity={0.5}
              strokeWidth={2}
            />
          ) : null,
        )}
        {new Array(12).fill(0).map((_, i) => (
          <path
            key={`h${i}`}
            d={`M${pt(pol(cx, cy, i * 30, r - (i % 3 ? 26 : 38)))} L${pt(pol(cx, cy, i * 30, r))}`}
            stroke={WHITE}
            strokeOpacity={0.9}
            strokeWidth={i % 3 ? 5 : 8}
            style={{ filter: "drop-shadow(0 1px 3px rgba(0,0,0,0.7))" }}
          />
        ))}
        {/* crisp wedge edges */}
        <path d={`M${cx} ${cy} L${pt(pol(cx, cy, A_FROM, r))}`} stroke={RED} strokeWidth={5} filter="url(#gr)" />
        <path
          d={`M${pt(pol(cx, cy, A_FROM, r))} A${r} ${r} 0 0 1 ${pt(pol(cx, cy, A_TO, r))}`}
          fill="none"
          stroke={RED}
          strokeWidth={9}
          filter="url(#gr)"
        />
        {/* hands at 2:10 */}
        <path
          d={`M${pt(pol(cx, cy, 60 + 180, 30))} L${pt(pol(cx, cy, 60, r * 0.9))}`}
          stroke={WHITE}
          strokeWidth={5}
          strokeLinecap="round"
          filter="url(#ga)"
        />
        <path
          d={`M${pt(pol(cx, cy, A_TO + 180, 22))} L${pt(pol(cx, cy, A_TO, r * 0.6))}`}
          stroke={AMBER}
          strokeWidth={14}
          strokeLinecap="round"
          filter="url(#ga)"
        />
        <circle cx={cx} cy={cy} r={13} fill={AMBER} stroke={INK} strokeWidth={5} />
        {/* the rule: red marker at 1 o'clock */}
        <path
          d={`M${pt(pol(cx, cy, A_FROM, r - 44))} L${pt(pol(cx, cy, A_FROM, r + 20))}`}
          stroke={INK}
          strokeWidth={20}
          strokeLinecap="round"
        />
        <path
          d={`M${pt(pol(cx, cy, A_FROM, r - 44))} L${pt(pol(cx, cy, A_FROM, r + 20))}`}
          stroke={RED}
          strokeWidth={11}
          strokeLinecap="round"
        />
        <SvgText x={pol(cx, cy, A_FROM, r + 30)[0] - 6} y={pol(cx, cy, A_FROM, r + 30)[1] + 4} size={31} fill={RED} text="1 PM" anchor="end" />
        <SvgText x={pol(cx, cy, A_TO, r + 22)[0]} y={pol(cx, cy, A_TO, r + 22)[1] + 8} size={31} fill={AMBER} text="2:10" />
      </Svg>
      <Kicker size={34} style={{ left: 902, top: 58 }} />
      <Words
        lines={[
          { t: "70", size: 300, color: AMBER, gap: 6, track: -14 },
          { t: "MIN", size: 150, color: AMBER, gap: -4 },
          { t: "PAST THE", size: 64, gap: 22 },
          { t: "DEADLINE", size: 64, color: RED },
        ]}
        style={{ left: 896, top: 100 }}
      />
      <Finish w={1280} h={720} vignette={0.42} grain={0.09} />
    </AbsoluteFill>
  );
};

// B: climber_two.jpg (same scene with a second, lower climber). The 330 FT scale was removed (it was the
// 1995 distance); a dotted line links the two climbers and the lower one carries "STILL CLIMBING". Figures, source px:
// upper 1050-1105 x 1052-1215; lower 900-965 x 1318-1490. Drawn at 0.62.
const B = { s: 0.62, left: -270, top: -228 };
const bx = (x: number) => B.left + x * B.s;
const by = (y: number) => B.top + y * B.s;

const Wait: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic
        src="climber_two.jpg"
        left={B.left}
        top={B.top}
        width={2752 * B.s}
        height={1536 * B.s}
        filter="contrast(1.1) brightness(1.02)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(6,10,18,0) 48%, rgba(6,10,18,0.3) 66%, rgba(6,10,18,0.55) 100%)",
        }}
      />
      <Svg w={1280} h={720}>
        <defs>
          <Glow id="gb" sd={4} />
        </defs>
        {/* dotted line from the upper climber down to the lower one (no distance claimed) */}
        <path d={`M${bx(1098)} ${by(1222)} Q${bx(1060)} ${by(1300)} ${bx(985)} ${by(1322)}`} fill="none" stroke={INK} strokeOpacity={0.6} strokeWidth={12} strokeLinecap="round" strokeDasharray="0.1 17" />
        <path d={`M${bx(1098)} ${by(1222)} Q${bx(1060)} ${by(1300)} ${bx(985)} ${by(1322)}`} fill="none" stroke={AMBER} strokeWidth={8} strokeLinecap="round" strokeDasharray="0.1 17" filter="url(#gb)" />
      </Svg>
      {/* tag beside the lower figure (never on it) */}
      <Chip text="STILL CLIMBING" size={27} color={WHITE} style={{ left: bx(990), top: by(1372) }} />
      {/* time tag beside the upper figure (never on it) */}
      <Chip text="2:10 PM" size={32} color={AMBER} style={{ left: bx(1120), top: by(1058) }} />
      <Kicker size={34} style={{ left: 814, top: 60 }} />
      <Words
        lines={[
          { t: "WAIT", size: 168 },
          { t: "FOR", size: 140, gap: 6 },
          { t: "HIM?", size: 180, color: RED, gap: 6 },
        ]}
        style={{ left: 806, top: 112 }}
      />
      <Finish w={1280} h={720} vignette={0.45} grain={0.09} />
    </AbsoluteFill>
  );
};

// C: night_huddle.jpg (Veo 45A, 1920x1080) + mission-clock timeline. Times: turnaround 1 pm (S1, hedged
// in the video), Hall on the summit 2:10 pm (S1), snow by ~4 pm (S12, S1), the night out (S1).
const C = { s: 0.78, left: -16, top: -60 };
const TL = { x0: 70, x1: 1030, y: 612 };
const STOPS = [
  { t: "1:00", l: "TURNAROUND", x: 0 },
  { t: "2:10", l: "SUMMIT", x: 0.28 },
  { t: "4:00", l: "SNOW", x: 0.64 },
  { t: "NIGHT", l: "", x: 1 },
];

const TooLate: React.FC = () => {
  const X = (f: number) => TL.x0 + (TL.x1 - TL.x0) * f;
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic
        src="night_huddle.jpg"
        left={C.left}
        top={C.top}
        width={1920 * C.s}
        height={1080 * C.s}
        filter="brightness(1.12) contrast(1.2) saturate(0.85)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(4,6,12,0.55) 0%, rgba(4,6,12,0.1) 34%, rgba(4,6,12,0) 55%, rgba(4,6,12,0.45) 78%, rgba(4,6,12,0.8) 100%)",
        }}
      />
      <Svg w={1280} h={720}>
        <defs>
          <Glow id="gc" sd={8} />
          <linearGradient id="hot" x1={X(0.64)} x2={X(1)} y1={0} y2={0} gradientUnits="userSpaceOnUse">
            <stop offset="0" stopColor={AMBER} />
            <stop offset="0.45" stopColor={RED} />
            <stop offset="1" stopColor={RED} />
          </linearGradient>
        </defs>
        {/* the plan (white) -> past the rule (amber) -> too late (red, glowing) */}
        <path d={`M${X(0)} ${TL.y} L${X(1)} ${TL.y}`} stroke={INK} strokeWidth={16} strokeOpacity={0.7} strokeLinecap="round" />
        <path d={`M${X(0)} ${TL.y} L${X(0.28)} ${TL.y}`} stroke={WHITE} strokeWidth={6} strokeOpacity={0.9} />
        <path d={`M${X(0.28)} ${TL.y} L${X(0.64)} ${TL.y}`} stroke={AMBER} strokeWidth={7} />
        <path d={`M${X(0.64)} ${TL.y} L${X(1)} ${TL.y}`} stroke="url(#hot)" strokeWidth={11} strokeLinecap="round" filter="url(#gc)" />
        {/* hour ticks */}
        {new Array(25).fill(0).map((_, i) => (
          <path key={i} d={`M${X(i / 24)} ${TL.y + 12} L${X(i / 24)} ${TL.y + (i % 4 ? 20 : 28)}`} stroke={WHITE} strokeOpacity={0.55} strokeWidth={2} />
        ))}
        {STOPS.map((s, i) => {
          const last = i === STOPS.length - 1;
          const c = i === 0 ? WHITE : i === 1 ? AMBER : RED;
          return (
            <g key={s.t}>
              <circle cx={X(s.x)} cy={TL.y} r={last ? 15 : 12} fill={c} stroke={INK} strokeWidth={5} filter={last ? "url(#gc)" : undefined} />
              <SvgText x={X(s.x)} y={TL.y - 50} size={40} fill={c} text={s.t} anchor={i === 0 ? "start" : last ? "end" : "middle"} track={0.01} />
              {s.l ? (
                <SvgText x={X(s.x)} y={TL.y - 22} size={22} fill={WHITE} text={s.l} anchor={i === 0 ? "start" : "middle"} track={0.12} weight={800} />
              ) : null}
            </g>
          );
        })}
      </Svg>
      <Kicker size={34} style={{ left: 66, top: 48 }} />
      <Words
        lines={[
          { t: "TOO", size: 178 },
          { t: "LATE", size: 178, color: RED },
        ]}
        style={{ left: 58, top: 92 }}
      />
      <Finish w={1280} h={720} vignette={0.5} grain={0.1} />
    </AbsoluteFill>
  );
};

export const LongThumbV3: React.FC<z.infer<typeof longThumbV3Schema>> = ({ variant }) =>
  variant === "seventy" ? <Seventy /> : variant === "wait" ? <Wait /> : <TooLate />;

// ---------------------------------------------------------------------------- Shorts, 1080x1920
// Words and subject sit inside y ~640-1280 where possible (16:9 centre crop is y 657-1264).

export const shortCoverV3Schema = z.object({
  id: z.enum(["rule_wedge", "rule_fusion", "tanks", "leftfordead", "lopsang"]),
});

// ① watch_gemini.jpg. Dial-plane homography fitted to the 12 printed hour markers
// (make_thumbs_v3_fx.py): dial (x to 3, y to 6, marker ring = 1) -> source px.
const WH = [
  [372.759071, 95.115459, 1410.795221],
  [15.009911, 294.32239, 739.139004],
  [0.017368, 0.030137, 1.0],
];
const dialPt = (deg: number, r: number): [number, number] => {
  const a = (deg * Math.PI) / 180;
  const X = Math.sin(a) * r;
  const Y = -Math.cos(a) * r;
  const w = WH[2][0] * X + WH[2][1] * Y + WH[2][2];
  return [(WH[0][0] * X + WH[0][1] * Y + WH[0][2]) / w, (WH[1][0] * X + WH[1][1] * Y + WH[1][2]) / w];
};
const W1 = { s: 1.3, px: 560, py: 900 }; // pivot (1410.8, 739.1) lands at (px, py)
const wo = (p: [number, number]): [number, number] => [
  W1.px + (p[0] - 1410.8) * W1.s,
  W1.py + (p[1] - 739.1) * W1.s,
];

// Creator's reading of the dial (3 Nov 2026, pass 2): the dial is printed rotated, so the fit's "12" marker
// (dial angle 0) is the 1 PM index and the short wide hand (dial angle ~30) is the hour hand at 2:10.
// The wedge runs clockwise 1 PM -> hour hand (R_FROM -> R_TO, fit frame).
const R_FROM = 0;
const R_TO = 30;

const Rule: React.FC<{ fusion: boolean }> = ({ fusion }) => {
  const left = W1.px - 1410.8 * W1.s;
  const top = W1.py - 739.1 * W1.s;
  const a = wo(dialPt(R_FROM, 0.86));
  const b = wo(dialPt(R_FROM, 1.2));
  const lab = wo(dialPt(R_FROM - 2, 1.33));
  const late = wo(dialPt((R_FROM + R_TO) / 2, 1.2));
  const t0 = wo(dialPt((R_FROM + R_TO) / 2 - 3, 1.2));
  const t1 = wo(dialPt((R_FROM + R_TO) / 2 + 3, 1.2));
  const lateRot = (Math.atan2(t1[1] - t0[1], t1[0] - t0[0]) * 180) / Math.PI;
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic src="watch_gemini.jpg" left={left} top={top} width={2752 * W1.s} height={1536 * W1.s} filter="contrast(1.06)" />
      <Pic
        src={fusion ? "v3fx/watch_fusion.png" : "v3fx/watch_wedge.png"}
        left={left + 940 * W1.s}
        top={top + 380 * W1.s}
        width={950 * W1.s}
        height={700 * W1.s}
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(4,6,12,0.55) 0%, rgba(4,6,12,0) 14%, rgba(4,6,12,0) 57%, rgba(4,6,12,0.72) 66%, rgba(4,6,12,0.85) 100%)",
        }}
      />
      <Svg w={1080} h={1920}>
        {/* red 1 PM marker laid on the real 1 PM index */}
        {fusion ? null : (
          <>
            <path d={`M${pt(a)} L${pt(b)}`} stroke={INK} strokeWidth={24} strokeLinecap="round" />
            <path d={`M${pt(a)} L${pt(b)}`} stroke={RED} strokeWidth={14} strokeLinecap="round" />
          </>
        )}
        {fusion ? (
          <>
            <path d={`M${pt(wo(dialPt(R_FROM, 1.15)))} L${pt(wo(dialPt(R_FROM, 1.24)))}`} stroke={INK} strokeWidth={22} strokeLinecap="round" />
            <path d={`M${pt(wo(dialPt(R_FROM, 1.15)))} L${pt(wo(dialPt(R_FROM, 1.24)))}`} stroke={RED} strokeWidth={12} strokeLinecap="round" />
          </>
        ) : null}
        <SvgText x={lab[0] + 34} y={lab[1] - 4} size={62} fill={RED} text="1 PM" anchor="end" track={0.02} />
        <SvgText x={late[0]} y={late[1]} size={42} fill={WHITE} text="LATE" anchor="middle" track={0.18} rotate={lateRot} />
      </Svg>
      <Kicker size={50} center style={{ left: 0, right: 0, top: 1262 }} />
      <Words
        align="center"
        lines={[
          { t: "THE 1 PM", size: 178, color: AMBER, gap: 0 },
          { t: "RULE", size: 230, color: RED, gap: 0 },
        ]}
        style={{ left: 0, right: 0, top: 1330 }}
      />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1740, display: "flex", justifyContent: "center" }}>
        <Chip text="He made it. Then he broke it." size={56} style={{ position: "relative" }} />
      </div>
      <Finish w={1080} h={1920} vignette={0.4} grain={0.08} />
    </AbsoluteFill>
  );
};

// ② cylinders_vertical.jpg (1536x2752). Drawn at 0.86 so the bottles fill the lower half.
const T2 = { s: 0.86, left: -120, top: 0 };
const Gauge: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => {
  const arc = (d0: number, d1: number, rr: number) =>
    `M${pt(pol(x, y, d0, rr))} A${rr} ${rr} 0 0 1 ${pt(pol(x, y, d1, rr))}`;
  return (
    <g style={{ filter: "drop-shadow(0 6px 14px rgba(0,0,0,0.7))" }}>
      <circle cx={x} cy={y} r={r} fill="rgba(6,10,18,0.9)" stroke={WHITE} strokeWidth={r * 0.09} />
      <path d={arc(-120, 60, r * 0.74)} fill="none" stroke={WHITE} strokeOpacity={0.35} strokeWidth={r * 0.12} />
      <path d={arc(60, 120, r * 0.74)} fill="none" stroke={AMBER} strokeWidth={r * 0.14} />
      {[-120, -60, 0, 60, 120].map((d) => (
        <path key={d} d={`M${pt(pol(x, y, d, r * 0.56))} L${pt(pol(x, y, d, r * 0.66))}`} stroke={WHITE} strokeWidth={r * 0.06} />
      ))}
      <path d={`M${pt(pol(x, y, 105 + 180, r * 0.12))} L${pt(pol(x, y, 105, r * 0.7))}`} stroke={AMBER} strokeWidth={r * 0.1} strokeLinecap="round" />
      <circle cx={x} cy={y} r={r * 0.11} fill={AMBER} />
      <text x={x} y={y + r * 0.5} fontFamily={INTER} fontWeight={900} fontSize={r * 0.3} fill={WHITE} textAnchor="middle" letterSpacing={r * 0.03}>
        FULL
      </text>
    </g>
  );
};

const Tanks: React.FC = () => {
  // radio waveform: steady, then a burst, ending in the stamp
  const y = 1085;
  const pts: string[] = [];
  for (let i = 0; i <= 140; i++) {
    const xx = -10 + i * 5.4;
    const env = i < 30 ? 0.15 : i < 110 ? 0.4 + 0.6 * Math.sin(((i - 30) / 80) * Math.PI) : 0.25;
    const v = Math.sin(i * 1.7) * Math.cos(i * 0.53) * 60 * env + Math.sin(i * 0.9) * 12 * env;
    pts.push(`${xx.toFixed(1)} ${(y + v).toFixed(1)}`);
  }
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic
        src="cylinders_vertical.jpg"
        left={T2.left}
        top={T2.top}
        width={1536 * T2.s}
        height={2752 * T2.s}
        filter="contrast(1.1) saturate(1.1)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(4,6,12,0.35) 0%, rgba(4,6,12,0.65) 30%, rgba(4,6,12,0.55) 52%, rgba(4,6,12,0) 66%)",
        }}
      />
      <Svg w={1080} h={1920}>
        <defs>
          <Glow id="gw" sd={6} />
          <filter id="rough">
            <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves={3} seed={4} result="n" />
            <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 2.5" result="m" />
            <feComposite in="SourceGraphic" in2="m" operator="in" />
          </filter>
        </defs>
        {/* radio waveform: saturated cyan, thick, dark outline + glow so it reads on a phone */}
        <polyline points={pts.join(" ")} fill="none" stroke={INK} strokeOpacity={0.85} strokeWidth={17} strokeLinejoin="round" strokeLinecap="round" />
        <polyline points={pts.join(" ")} fill="none" stroke={CYAN} strokeWidth={8} strokeLinejoin="round" strokeLinecap="round" filter="url(#gw)" />
        {/* EMPTY stamp: bright saturated red, distressed, with a dark halo behind it for legibility */}
        <g transform="rotate(-11 790 1085)" style={{ filter: "drop-shadow(0 0 10px rgba(0,0,0,0.75))" }}>
          <g filter="url(#rough)">
            <rect x={572} y={1015} width={436} height={140} rx={10} fill="none" stroke={STAMP_RED} strokeWidth={14} />
            <text x={790} y={1124} fontFamily={INTER} fontWeight={900} fontSize={100} fill={STAMP_RED} textAnchor="middle" letterSpacing={10}>
              EMPTY
            </text>
          </g>
        </g>
        <SvgText x={40} y={1036} size={36} fill={CYAN} text="RADIO" track={0.2} weight={900} />
        <Gauge x={124} y={1694} r={90} />
        <Gauge x={528} y={1766} r={90} />
      </Svg>
      <Kicker size={50} center style={{ left: 0, right: 0, top: 500 }} />
      <Words
        align="center"
        lines={[
          { t: "2 FULL", size: 230, color: AMBER },
          { t: "TANKS", size: 230, color: AMBER },
        ]}
        style={{ left: 0, right: 0, top: 566 }}
      />
      <Finish w={1080} h={1920} vignette={0.4} grain={0.09} />
    </AbsoluteFill>
  );
};

// ③ shredded_tent.jpg: a faint heartbeat that weakens and ends in a red "?" (suspense, not a flatline).
const LeftForDead: React.FC = () => {
  const y = 1330;
  const beats = [1, 0.75, 0.5, 0.3, 0.16];
  let d = `M-10 ${y}`;
  let x = -10;
  beats.forEach((a, i) => {
    const gap = 50 + i * 22;
    d += ` L${x + gap} ${y}`;
    x += gap;
    d += ` L${x + 12} ${y + 24 * a} L${x + 28} ${y - 150 * a} L${x + 46} ${y + 64 * a} L${x + 60} ${y}`;
    x += 60;
  });
  d += ` L${x + 90} ${y}`;
  const end = x + 90;
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic src="shredded_tent.jpg" left={540 - 900 * 2} top={960 - 560 * 2} width={3840} height={2160} filter="contrast(1.1) brightness(0.9)" />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(4,6,12,0.2) 0%, rgba(4,6,12,0.7) 30%, rgba(4,6,12,0.72) 50%, rgba(4,6,12,0.55) 64%, rgba(4,6,12,0.1) 80%)",
        }}
      />
      <Svg w={1080} h={1920}>
        <defs>
          <Glow id="gh" sd={6} />
          <linearGradient id="fade" x1={0} x2={end} y1={0} y2={0} gradientUnits="userSpaceOnUse">
            <stop offset="0" stopColor={WHITE} stopOpacity={0.95} />
            <stop offset="0.75" stopColor={WHITE} stopOpacity={0.45} />
            <stop offset="1" stopColor={RED} stopOpacity={0.9} />
          </linearGradient>
        </defs>
        <path d={d} fill="none" stroke="url(#fade)" strokeWidth={6} strokeLinejoin="round" filter="url(#gh)" />
        <SvgText x={end + 70} y={y + 62} size={190} fill={RED} text="?" anchor="middle" track={0} />
      </Svg>
      <Kicker size={50} center style={{ left: 0, right: 0, top: 590 }} />
      <Words
        align="center"
        lines={[
          { t: "LEFT", size: 230, color: AMBER },
          { t: "FOR DEAD", size: 190, color: RED, gap: 4 },
        ]}
        style={{ left: 0, right: 0, top: 660 }}
      />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1100, display: "flex", justifyContent: "center" }}>
        <Chip text="A night in the storm" size={58} style={{ position: "relative" }} />
      </div>
      <Finish w={1080} h={1920} vignette={0.45} grain={0.1} />
    </AbsoluteFill>
  );
};

// ④ two_climbers_vertical.jpg (1536x2752). Figures, source px: rear 700-760 x 1795-2040 (lamp 722,1815),
// front 780-900 x 1750-2050 (lamp 870,1775). A glowing amber rope between their harnesses: the tether,
// a symbol of "he wouldn't leave", not a claim about how they were roped.
const T4 = { s: 1.1, fx: 800, fy: 1900, x: 560, y: 1430 };
const t4 = (x: number, y: number): [number, number] => [T4.x + (x - T4.fx) * T4.s, T4.y + (y - T4.fy) * T4.s];

const Lopsang: React.FC = () => {
  const p0 = t4(752, 1900);
  const p1 = t4(836, 1888);
  const c = t4(790, 1985);
  // the rope continues up-slope out of frame behind the front climber: the line he holds to
  const p2 = t4(940, 1840);
  const p3 = t4(1560, 1620);
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Pic
        src="two_climbers_vertical.jpg"
        left={T4.x - T4.fx * T4.s}
        top={T4.y - T4.fy * T4.s}
        width={1536 * T4.s}
        height={2752 * T4.s}
        filter="contrast(1.12) brightness(1.04)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(4,6,12,0.3) 0%, rgba(4,6,12,0.6) 30%, rgba(4,6,12,0.45) 52%, rgba(4,6,12,0) 62%)",
        }}
      />
      <Svg w={1080} h={1920}>
        <defs>
          <Glow id="gl" sd={7} />
        </defs>
        <path d={`M${pt(p0)} Q${pt(c)} ${pt(p1)}`} fill="none" stroke={AMBER} strokeWidth={6} strokeLinecap="round" filter="url(#gl)" />
        <path
          d={`M${pt(p1)} Q${pt(t4(880, 1905))} ${pt(p2)} T${pt(p3)}`}
          fill="none"
          stroke={AMBER}
          strokeOpacity={0.7}
          strokeWidth={5}
          strokeLinecap="round"
          filter="url(#gl)"
        />
      </Svg>
      <Kicker size={50} center style={{ left: 0, right: 0, top: 470 }} />
      <Words
        align="center"
        lines={[
          { t: "HE WOULDN'T", size: 150, color: WHITE },
          { t: "LEAVE HIS", size: 150, color: AMBER },
          { t: "LEADER", size: 200, color: AMBER },
        ]}
        style={{ left: 0, right: 0, top: 545 }}
      />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1060, display: "flex", justifyContent: "center" }}>
        <Chip text="Without bottled oxygen" size={56} style={{ position: "relative" }} />
      </div>
      <Finish w={1080} h={1920} vignette={0.45} grain={0.1} />
    </AbsoluteFill>
  );
};

export const ShortCoverV3: React.FC<z.infer<typeof shortCoverV3Schema>> = ({ id }) => {
  if (id === "rule_wedge") return <Rule fusion={false} />;
  if (id === "rule_fusion") return <Rule fusion />;
  if (id === "tanks") return <Tanks />;
  if (id === "leftfordead") return <LeftForDead />;
  return <Lopsang />;
};
