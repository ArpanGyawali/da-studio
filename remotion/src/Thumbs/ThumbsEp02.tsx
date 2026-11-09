import { loadFont } from "@remotion/google-fonts/Inter";
import React from "react";
import { AbsoluteFill, CalculateMetadataFunction, Img, staticFile } from "remotion";
import { z } from "zod";
import { E2 } from "../Ep02/style";

// Episode 02 (Manaslu 2022) long-video thumbnails, 1280x720.
//   A1 "4 DAYS LATER": bright summit (real photo) + a generic notification card with her own words + orange dot.
//   A2 the same with a slot for a creator-made (Gemini) anonymous goggled climber: drop the file at
//      remotion/public/episodes/02/thumbs/goggle_climber.jpg (until then a marked placeholder shows).
//   B  "SAME HOUR": Sandip's real 26 Sep 2022 avalanche frame | thin orange line | the bright summit.
//   C  "6 METRES": glowing ridge diagram, fore-summit grey, true summit orange.
//   D  "4 DAYS LATER" with her: her REAL photo (World Economic Forum, CC BY 3.0, Commons "Hilaree Nelson (cropped).jpg",
//      copied as thumbs/hilaree_wef_commons.jpg) in B&W on the left, the bright summit + orange dot on the right, the
//      23 SEP card small. Creator-approved 9 Nov 2026. Only crop, scale, B&W and gentle contrast on her photo: no AI,
//      no retouching, no background replacement.
// Media (public/episodes/02/thumbs -> punim0406/da_media/ep02/thumbs):
//   summit_sunuwargr.jpg   "Mount Manaslu (8,163 m) close-up view from Samagaun", Sunuwargr, CC BY-SA 4.0 (3200 px copy)
//   sandip_avalanche_f04.jpg  Mountaineer Sandip, NGwfFxpbKUY at 4.0 s, crop above the burnt-in title, 2x; permission
//                          on file (visuals/permissions evidence/T1-5.png)
// Rules: no real person's face; one focal point; <= 4 big words; bottom-right corner clear (duration stamp).

const { fontFamily: INTER } = loadFont("normal", {
  weights: ["500", "600", "800", "900"],
  subsets: ["latin"],
});

const W = 1280;
const H = 720;
const INK = "rgba(5,10,18,0.96)";
const SHADOW = "0 6px 24px rgba(0,0,0,0.75), 0 2px 6px rgba(0,0,0,0.85)";
const thumb = (f: string) => staticFile(`episodes/02/thumbs/${f}`);

// Summit photo (3200x2133 copy). Summit tip at (1727, 311) in that copy.
const SUMMIT_SRC = { w: 3200, h: 2133, tipX: 1727, tipY: 311 };
const placeSummit = (width: number, tipX: number, tipY: number) => {
  const k = width / SUMMIT_SRC.w;
  return {
    left: tipX - SUMMIT_SRC.tipX * k,
    top: tipY - SUMMIT_SRC.tipY * k,
    width,
    height: SUMMIT_SRC.h * k,
  };
};

// ---------------------------------------------------------------------------- shared pieces

const Finish: React.FC<{ vignette?: number; grain?: number }> = ({ vignette = 0.45, grain = 0.08 }) => (
  <>
    <AbsoluteFill
      style={{
        background: `radial-gradient(ellipse 80% 76% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,${vignette}) 100%)`,
      }}
    />
    <svg
      viewBox={`0 0 ${W} ${H}`}
      style={{ position: "absolute", left: 0, top: 0, width: W, height: H, mixBlendMode: "overlay", opacity: grain }}
    >
      <filter id="grain2">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width={W} height={H} filter="url(#grain2)" />
    </svg>
  </>
);

type Word = { t: string; size: number; color?: string; gap?: number };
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
          fontWeight: 900,
          fontSize: l.size,
          lineHeight: 0.92,
          letterSpacing: -l.size * 0.025,
          color: l.color ?? E2.white,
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

// Small "MANASLU 2022" pill.
export const Pill: React.FC<{ style: React.CSSProperties }> = ({ style }) => (
  <div
    style={{
      position: "absolute",
      display: "flex",
      alignItems: "center",
      gap: 10,
      padding: "7px 16px 7px 13px",
      borderRadius: 999,
      background: "rgba(8,17,28,0.88)",
      border: `2px solid ${E2.orange}`,
      boxShadow: "0 4px 16px rgba(0,0,0,0.45)",
      ...style,
    }}
  >
    <div style={{ width: 11, height: 11, borderRadius: 99, background: E2.orange }} />
    <div
      style={{
        fontFamily: INTER,
        fontWeight: 800,
        fontSize: 27,
        letterSpacing: 4,
        color: E2.white,
        whiteSpace: "nowrap",
      }}
    >
      MANASLU 2022
    </div>
  </div>
);

// Orange marker on the true summit (glow + ring + dot).
const SummitDot: React.FC<{ x: number; y: number; r?: number }> = ({ x, y, r = 8 }) => (
  <svg
    viewBox={`0 0 ${W} ${H}`}
    style={{ position: "absolute", left: 0, top: 0, width: W, height: H, overflow: "visible" }}
  >
    <defs>
      <filter id={`dotGlow${x}`} x="-200%" y="-200%" width="500%" height="500%">
        <feGaussianBlur stdDeviation={r * 0.9} />
      </filter>
    </defs>
    <circle cx={x} cy={y} r={r * 2.6} fill={E2.orange} opacity={0.75} filter={`url(#dotGlow${x})`} />
    <circle cx={x} cy={y} r={r * 2.2} fill="none" stroke={E2.orange} strokeWidth={2.5} opacity={0.85} />
    <circle cx={x} cy={y} r={r + 3} fill={INK} />
    <circle cx={x} cy={y} r={r} fill={E2.orange} />
  </svg>
);

// ---------------------------------------------------------------------------- A: 4 DAYS LATER

// Her Instagram post, 23 Sep 2022 (about the 22 Sep turnaround), as quoted in S12 / S31 / S33:
// "Yesterday we ended our summit bid when we decided it was too dangerous to move from C3 to C4."
export const NoticeCard: React.FC<{ date: string; style: React.CSSProperties }> = ({ date, style }) => (
  <div
    style={{
      position: "absolute",
      width: 540,
      padding: "20px 26px 24px 24px",
      borderRadius: 26,
      background: "rgba(10,20,33,0.93)",
      border: "1.5px solid rgba(143,195,232,0.35)",
      boxShadow: "0 18px 50px rgba(0,0,0,0.55), 0 3px 10px rgba(0,0,0,0.5)",
      ...style,
    }}
  >
    <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
      {/* generic avatar: initials, no platform logo */}
      <div
        style={{
          width: 46,
          height: 46,
          borderRadius: 99,
          background: E2.panel,
          border: `2px solid ${E2.orange}`,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: INTER,
          fontWeight: 800,
          fontSize: 18,
          color: E2.white,
          letterSpacing: 1,
        }}
      >
        HN
      </div>
      <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 25, color: E2.white, whiteSpace: "nowrap" }}>
        Hilaree Nelson
      </div>
      <div style={{ flex: 1 }} />
      <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 25, color: E2.orange, letterSpacing: 2, whiteSpace: "nowrap" }}>
        {date}
      </div>
    </div>
    <div
      style={{
        marginTop: 14,
        fontFamily: INTER,
        fontWeight: 900,
        fontSize: 58,
        lineHeight: 1,
        letterSpacing: -1.2,
        color: E2.white,
        whiteSpace: "nowrap",
      }}
    >
      “…too dangerous
    </div>
    <div
      style={{
        marginTop: 8,
        fontFamily: INTER,
        fontWeight: 600,
        fontSize: 31,
        color: E2.mist,
        whiteSpace: "nowrap",
      }}
    >
      to move from C3 to C4…”
    </div>
  </div>
);

// Slot for the creator's Gemini image (anonymous goggled climber, no recognisable face).
const ClimberSlot: React.FC<{ src: string; exists: boolean; box: { left: number; top: number; width: number; height: number } }> = ({
  src,
  exists,
  box,
}) => {
  const mask = "linear-gradient(to right, rgba(0,0,0,0) 0%, rgba(0,0,0,1) 22%), linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,1) 18%)";
  if (exists) {
    return (
      <div
        style={{
          position: "absolute",
          ...box,
          WebkitMaskImage: mask,
          WebkitMaskComposite: "source-in",
          maskImage: mask,
          maskComposite: "intersect",
        }}
      >
        <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 30%" }} />
      </div>
    );
  }
  return (
    <div
      style={{
        position: "absolute",
        ...box,
        border: "4px dashed #FF2BD6",
        background: "rgba(40,0,40,0.45)",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 10,
        fontFamily: INTER,
        color: "#FFFFFF",
        textAlign: "center",
      }}
    >
      <div style={{ fontWeight: 900, fontSize: 34, letterSpacing: 2 }}>PLACEHOLDER</div>
      <div style={{ fontWeight: 600, fontSize: 22, lineHeight: 1.3 }}>
        Gemini image:
        <br />
        anonymous goggled climber
        <br />
        (no recognisable face)
      </div>
      <div style={{ fontWeight: 800, fontSize: 18, color: "#FFB3F0" }}>{src.replace("episodes/02/thumbs/", "thumbs/")}</div>
    </div>
  );
};

const FourDays: React.FC<{ date: string; climber: boolean; climberSrc: string; climberExists: boolean }> = ({
  date,
  climber,
  climberSrc,
  climberExists,
}) => {
  const tip = climber ? { x: 1000, y: 120 } : { x: 905, y: 128 };
  const pic = placeSummit(climber ? 2050 : 2350, tip.x, tip.y);
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
      <Img
        src={thumb("summit_sunuwargr.jpg")}
        style={{ position: "absolute", ...pic, filter: "contrast(1.06) saturate(1.08)" }}
      />
      {/* deepen the sky behind the words (left), keep the summit bright */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(6,14,26,0.78) 0%, rgba(6,14,26,0.55) 34%, rgba(6,14,26,0) 58%)",
        }}
      />
      <AbsoluteFill
        style={{ background: "linear-gradient(0deg, rgba(6,14,26,0.55) 0%, rgba(6,14,26,0) 38%)" }}
      />
      {climber ? (
        <ClimberSlot src={climberSrc} exists={climberExists} box={{ left: 820, top: 250, width: 330, height: 470 }} />
      ) : null}
      <SummitDot x={tip.x} y={tip.y} />
      <Pill style={{ left: 48, top: 40 }} />
      <Words
        lines={[
          { t: "4 DAYS", size: 150, color: E2.orange },
          { t: "LATER", size: 150, gap: 4 },
        ]}
        style={{ left: 44, top: 104 }}
      />
      <NoticeCard date={date} style={{ left: 48, top: 432 }} />
      <Finish vignette={0.35} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------- B: SAME HOUR

const Clock: React.FC<{ h: number; m: number; size: number; color: string }> = ({ h, m, size, color }) => {
  const c = size / 2;
  const r = size / 2 - 3;
  const hand = (deg: number, len: number, w: number) => {
    const a = (deg * Math.PI) / 180;
    return (
      <line
        x1={c}
        y1={c}
        x2={c + Math.sin(a) * len}
        y2={c - Math.cos(a) * len}
        stroke={color}
        strokeWidth={w}
        strokeLinecap="round"
      />
    );
  };
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
      <circle cx={c} cy={c} r={r} fill="none" stroke={color} strokeWidth={3.5} />
      {hand(((h % 12) + m / 60) * 30, r * 0.52, 4.5)}
      {hand(m * 6, r * 0.78, 3)}
      <circle cx={c} cy={c} r={3} fill={color} />
    </svg>
  );
};

const TimeChip: React.FC<{
  h: number;
  m: number;
  time: string;
  label: string;
  color: string;
  style: React.CSSProperties;
}> = ({ h, m, time, label, color, style }) => (
  <div
    style={{
      position: "absolute",
      display: "flex",
      alignItems: "center",
      gap: 12,
      padding: "9px 18px 9px 12px",
      borderRadius: 16,
      background: "rgba(8,17,28,0.9)",
      boxShadow: "0 6px 20px rgba(0,0,0,0.5)",
      ...style,
    }}
  >
    <Clock h={h} m={m} size={44} color={color} />
    <div style={{ display: "flex", flexDirection: "column" }}>
      <div style={{ fontFamily: INTER, fontWeight: 900, fontSize: 36, lineHeight: 1, color, whiteSpace: "nowrap" }}>
        {time}
      </div>
      <div
        style={{
          fontFamily: INTER,
          fontWeight: 800,
          fontSize: 17,
          letterSpacing: 3,
          marginTop: 4,
          color: E2.mist,
          whiteSpace: "nowrap",
        }}
      >
        {label}
      </div>
    </div>
  </div>
);

// Split line from (TOP_X, 0) to (BOT_X, 720).
const TOP_X = 700;
const BOT_X = 600;

const SameHour: React.FC = () => {
  const tip = { x: 960, y: 196 };
  const pic = placeSummit(2050, tip.x, tip.y);
  // Avalanche frame 1216x900 drawn at 1:1; the powder cloud (frame x 400-1000, y 400-740) sits in the
  // left panel with the serac band above it for context. The tiny dark specks low in the clip stay off-frame.
  const av = { left: -370, top: -178, width: 1216, height: 900 };
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
      <Img
        src={thumb("sandip_avalanche_f04.jpg")}
        style={{ position: "absolute", ...av, filter: "contrast(1.22) brightness(0.88) saturate(0.85)" }}
      />
      {/* cold, dimmer left half: the avalanche side is the "dark" story */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: "linear-gradient(180deg, rgba(8,17,28,0.35) 0%, rgba(8,17,28,0) 40%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          clipPath: `polygon(${TOP_X}px 0, ${W}px 0, ${W}px ${H}px, ${BOT_X}px ${H}px)`,
        }}
      >
        <Img src={thumb("summit_sunuwargr.jpg")} style={{ position: "absolute", ...pic, filter: "contrast(1.05) saturate(1.08)" }} />
      </div>
      {/* the thin orange line */}
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0, width: W, height: H }}>
        <defs>
          <filter id="lineGlow" x="-50%" y="-10%" width="200%" height="120%">
            <feGaussianBlur stdDeviation="5" />
          </filter>
        </defs>
        <line x1={TOP_X} y1={-10} x2={BOT_X} y2={H + 10} stroke={INK} strokeWidth={12} />
        <line x1={TOP_X} y1={-10} x2={BOT_X} y2={H + 10} stroke={E2.orange} strokeWidth={10} opacity={0.6} filter="url(#lineGlow)" />
        <line x1={TOP_X} y1={-10} x2={BOT_X} y2={H + 10} stroke={E2.orange} strokeWidth={5} />
      </svg>
      {/* bottom scrim for the words */}
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(6,12,22,0.82) 0%, rgba(6,12,22,0.4) 26%, rgba(6,12,22,0) 46%)" }} />
      <SummitDot x={tip.x} y={tip.y} />
      <Pill style={{ left: 40, top: 36 }} />
      <TimeChip h={11} m={30} time="~11:30" label="AVALANCHE" color={E2.ice} style={{ left: 40, top: 104 }} />
      <TimeChip h={10} m={42} time="10:42" label="SUMMIT" color={E2.orange} style={{ left: 1032, top: 36 }} />
      <Words
        lines={[{ t: "SAME HOUR", size: 148 }]}
        align="center"
        style={{ left: 0, width: W, top: 520 }}
      />
      <Finish vignette={0.3} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------- C: 6 METRES

// Ridge from Ep02/Ridge.tsx (1920x1080 geometry), shown through a zoomed viewBox.
const RIDGE =
  "M 60 980 L 260 860 L 430 742 L 560 640 L 650 566 L 720 520 L 790 534 L 880 548 L 980 520 L 1080 452 L 1180 392 L 1214 398 L 1262 430 L 1250 446 L 1300 470 L 1430 590 L 1600 730 L 1780 880 L 1900 980";
const RIDGE_FILL = `${RIDGE} L 1920 1080 L 0 1080 Z`;
const F = { x: 720, y: 520 };
const T = { x: 1180, y: 392 };
// viewBox: x 420..1620 (1200 wide), y 205..880 (675 high) -> scale 1280/1200.
const VB = { x: 420, y: 230, w: 1200, h: 675 };
const k = W / VB.w;
const toPx = (p: { x: number; y: number }) => ({ x: (p.x - VB.x) * k, y: (p.y - VB.y) * k });

const SixMetres: React.FC = () => {
  const f = toPx(F);
  const t = toPx(T);
  const bx = 1390; // bracket x in ridge units
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 70% 80% at 62% 30%, #173250 0%, ${E2.deep} 45%, ${E2.ink} 100%)` }}>
      <svg
        viewBox={`${VB.x} ${VB.y} ${VB.w} ${VB.h}`}
        style={{ position: "absolute", left: 0, top: 0, width: W, height: H }}
      >
        <defs>
          <linearGradient id="c6fill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#2E5070" stopOpacity={0.95} />
            <stop offset="0.6" stopColor={E2.deep} />
            <stop offset="1" stopColor={E2.ink} />
          </linearGradient>
          <filter id="c6glow" x="-20%" y="-50%" width="140%" height="200%">
            <feGaussianBlur stdDeviation="9" />
          </filter>
          <filter id="c6glowO" x="-200%" y="-200%" width="500%" height="500%">
            <feGaussianBlur stdDeviation="14" />
          </filter>
        </defs>
        <path d={RIDGE_FILL} fill="url(#c6fill)" />
        {/* glow + line */}
        <path d={RIDGE} fill="none" stroke={E2.ice} strokeWidth={14} opacity={0.55} filter="url(#c6glow)" strokeLinejoin="round" />
        <path d={RIDGE} fill="none" stroke={E2.white} strokeWidth={4.5} strokeLinejoin="round" />
        <path d="M 1214 398 L 1262 430 L 1250 446 Z" fill={E2.white} opacity={0.3} />
        {/* level lines + bracket */}
        <line x1={F.x} y1={F.y} x2={bx} y2={F.y} stroke={E2.mist} strokeWidth={3} strokeDasharray="3 11" strokeLinecap="round" />
        <line x1={T.x} y1={T.y} x2={bx} y2={T.y} stroke={E2.orange} strokeWidth={3} strokeDasharray="3 11" strokeLinecap="round" />
        <line x1={bx} y1={F.y} x2={bx} y2={T.y} stroke={E2.white} strokeWidth={4} />
        <line x1={bx - 16} y1={F.y} x2={bx + 16} y2={F.y} stroke={E2.white} strokeWidth={4} />
        <line x1={bx - 16} y1={T.y} x2={bx + 16} y2={T.y} stroke={E2.white} strokeWidth={4} />
        {/* fore-summit: grey */}
        <circle cx={F.x} cy={F.y} r={13} fill={INK} />
        <circle cx={F.x} cy={F.y} r={10} fill={E2.slate} stroke={E2.mist} strokeWidth={2} />
        {/* true summit: orange glow */}
        <circle cx={T.x} cy={T.y} r={34} fill={E2.orange} opacity={0.8} filter="url(#c6glowO)" />
        <circle cx={T.x} cy={T.y} r={27} fill="none" stroke={E2.orange} strokeWidth={3.5} />
        <circle cx={T.x} cy={T.y} r={15} fill={INK} />
        <circle cx={T.x} cy={T.y} r={12} fill={E2.orange} />
      </svg>
      {/* small labels */}
      <div style={{ position: "absolute", left: f.x - 160, top: f.y - 74, width: 320, textAlign: "center", fontFamily: INTER, fontWeight: 800, fontSize: 25, letterSpacing: 4, color: E2.mist, textShadow: SHADOW }}>
        FORE-SUMMIT
      </div>
      <div style={{ position: "absolute", left: t.x - 160, top: t.y - 90, width: 320, textAlign: "center", fontFamily: INTER, fontWeight: 800, fontSize: 27, letterSpacing: 4, color: E2.orange, textShadow: SHADOW }}>
        TRUE SUMMIT
      </div>
      <Words lines={[{ t: "6 METRES", size: 150, color: E2.white }]} style={{ left: 44, top: 468 }} />
      <Pill style={{ left: 50, top: 36 }} />
      <div style={{ position: "absolute", left: 52, bottom: 30, fontFamily: INTER, fontWeight: 600, fontSize: 18, letterSpacing: 2, color: E2.slate }}>
        NOT TO SCALE
      </div>
      <Finish vignette={0.35} grain={0.07} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------- D: 4 DAYS LATER (her photo)

export const HILAREE_SRC = "episodes/02/thumbs/hilaree_wef_commons.jpg"; // 759x966, WEF CC BY 3.0
// Right side: the real summit photo, or (once the creator drops it in) an AI-enhanced Manaslu (Gemini):
// visuals/media_incoming/gemini/D_right.jpg, served as episodes/02/gemini/D_right.jpg. Its summit tip (image px)
// goes in D_RIGHT.tip so the orange dot sits on the summit.
export const D_RIGHT = { file: "episodes/02/gemini/D_right.jpg", w: 2752, h: 1536, tip: [1460, 160] as [number, number], k: 0.585, at: { x: 905, y: 96 } };
const FourDaysPortrait: React.FC<{ date: string; aiRight: boolean }> = ({ date, aiRight }) => {
  const tip = { x: 905, y: 205 };
  const pic = placeSummit(2120, tip.x, tip.y);
  // AI right side: summit tip (1460, 160 in the 2752x1536 file) at (905, 96), scale 0.585 -> fills the frame; the plume runs right
  const kAi = D_RIGHT.k;
  const ai = { left: D_RIGHT.at.x - D_RIGHT.tip[0] * kAi, top: D_RIGHT.at.y - D_RIGHT.tip[1] * kAi, width: D_RIGHT.w * kAi, height: D_RIGHT.h * kAi };
  const dot = aiRight ? D_RIGHT.at : tip;
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
      {aiRight ? (
        <Img src={staticFile(D_RIGHT.file)} style={{ position: "absolute", ...ai }} />
      ) : (
        <Img src={thumb("summit_sunuwargr.jpg")} style={{ position: "absolute", ...pic, filter: "contrast(1.06) saturate(1.08)" }} />
      )}
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(6,14,26,0.55) 0%, rgba(6,14,26,0) 40%)" }} />
      {/* her photo, left ~45 %, B&W, soft edge into the mountain */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: 600,
          height: H,
          WebkitMaskImage: "linear-gradient(to right, rgba(0,0,0,1) 78%, rgba(0,0,0,0) 100%)",
          maskImage: "linear-gradient(to right, rgba(0,0,0,1) 78%, rgba(0,0,0,0) 100%)",
        }}
      >
        <Img
          src={staticFile(HILAREE_SRC)}
          style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 22%", filter: "grayscale(1) contrast(1.08) brightness(0.98)" }}
        />
        <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(6,14,26,0.85) 0%, rgba(6,14,26,0.35) 38%, rgba(6,14,26,0) 60%)" }} />
      </div>
      <SummitDot x={dot.x} y={dot.y} />
      <Pill style={aiRight ? { left: 968, top: 434 } : { right: 40, top: 36 }} />
      <Words
        lines={[
          { t: "4 DAYS", size: 118, color: E2.orange },
          { t: "LATER", size: 118, gap: 2 },
        ]}
        style={{ left: 36, top: 462 }}
      />
      <div style={{ position: "absolute", left: 640, top: 500, width: 540, transform: "scale(0.82)", transformOrigin: "0 0" }}>
        <NoticeCard date={date} style={{ left: 0, top: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 646, top: 436, padding: "6px 16px 8px", borderRadius: 999, background: E2.orange, boxShadow: "0 4px 14px rgba(0,0,0,0.5)", fontFamily: INTER, fontWeight: 900, fontSize: 28, letterSpacing: 2, color: E2.ink, whiteSpace: "nowrap" }}>
        WHAT CHANGED?
      </div>
      <Finish vignette={0.3} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------- AI images (Gemini, creator, 9 Nov 2026)
// goggle_climber.jpg / ridge_two_summits.jpg (2752x1536): anonymous, no faces, no logos (checked by the main session).
// AI images: no on-image label on thumbnails, but the upload ticks "altered or synthetic content" (shorts.md).

// A2: the masked climber with the summit in the goggles (left), words and card on the clear sky (right).
const FourDaysClimber: React.FC<{ date: string; src: string }> = ({ date, src }) => (
  <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
    <Img src={staticFile(src)} style={{ position: "absolute", left: -20, top: 0, width: 1320, height: 737, objectFit: "cover", filter: "contrast(1.04)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(6,14,26,0) 52%, rgba(6,14,26,0.45) 100%)" }} />
    <Pill style={{ right: 40, top: 36 }} />
    <Words
      lines={[
        { t: "4 DAYS", size: 138, color: E2.orange },
        { t: "LATER", size: 138, gap: 4 },
      ]}
      align="right"
      style={{ right: 40, top: 104 }}
    />
    <div style={{ position: "absolute", left: 700, top: 420, width: 540, transform: "scale(0.98)", transformOrigin: "100% 0" }}>
      <NoticeCard date={date} style={{ left: 0, top: 0 }} />
    </div>
    <Finish vignette={0.3} />
  </AbsoluteFill>
);

// Small photo label on a dark chip (leader lines are drawn separately).
const LabelChip: React.FC<{ text: string; accent?: boolean; style: React.CSSProperties }> = ({ text, accent, style }) => (
  <div
    style={{
      position: "absolute",
      padding: "5px 13px 7px",
      borderRadius: 10,
      background: "rgba(8,17,28,0.88)",
      border: `1.5px solid ${accent ? E2.orange : "rgba(255,255,255,0.55)"}`,
      fontFamily: INTER,
      fontWeight: 800,
      fontSize: 26,
      color: accent ? E2.orange : E2.white,
      whiteSpace: "nowrap",
      ...style,
    }}
  >
    {text}
  </div>
);

// C2: the photo version of "6 METRES": the lower top (climbers, flags) and the golden true summit, joined by a thin
// dotted line, a grey dot and the orange dot; a subtle bracket only (no survey-style measurement line).
export const RIDGE_SRC = { file: "episodes/02/thumbs/ridge_two_summits.jpg", w: 2752, h: 1536, tip: [1690, 445], bump: [1120, 690] } as const;
const SixMetresPhoto: React.FC = () => {
  const k = H / RIDGE_SRC.h;
  const w = RIDGE_SRC.w * k;
  const ox = (W - w) / 2;
  const P = (p: readonly number[]) => ({ x: ox + p[0] * k, y: p[1] * k });
  const tip = P(RIDGE_SRC.tip);
  const bump = P(RIDGE_SRC.bump);
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
      <Img src={staticFile(RIDGE_SRC.file)} style={{ position: "absolute", left: ox, top: 0, width: w, height: H, filter: "contrast(1.04)" }} />
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(6,14,26,0.6) 0%, rgba(6,14,26,0) 34%)" }} />
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0, width: W, height: H }}>
        <line x1={bump.x} y1={bump.y - 26} x2={tip.x} y2={tip.y - 8} stroke="rgba(255,255,255,0.9)" strokeWidth={3} strokeDasharray="2 9" strokeLinecap="round" />
        <circle cx={bump.x} cy={bump.y - 26} r={7} fill={E2.slate} stroke={INK} strokeWidth={2.5} />
        <path d={`M ${tip.x + 40} ${tip.y - 8} h 12 V ${bump.y - 26} h -12`} fill="none" stroke="rgba(255,255,255,0.7)" strokeWidth={2.5} />
      </svg>
      <SummitDot x={tip.x} y={tip.y - 8} r={7} />
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0, width: W, height: H }}>
        <polyline points={`${bump.x - 14},${bump.y - 62} ${bump.x - 70},${bump.y - 140} ${bump.x - 120},${bump.y - 140}`} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={2.5} />
        <polyline points={`${tip.x + 22},${tip.y - 22} ${tip.x + 70},${tip.y - 70} ${tip.x + 110},${tip.y - 70}`} fill="none" stroke={E2.orange} strokeWidth={2.5} />
      </svg>
      <LabelChip text="where most stopped" style={{ right: W - (bump.x - 124), top: bump.y - 162 }} />
      <LabelChip text="the real top" accent style={{ left: tip.x + 114, top: tip.y - 92 }} />
      <Pill style={{ left: 40, top: 36 }} />
      <Words lines={[{ t: "6 METRES", size: 150 }]} style={{ left: 40, top: 534 }} />
      <div style={{ position: "absolute", left: 46, top: 470, fontFamily: INTER, fontWeight: 900, fontSize: 56, color: E2.orange, letterSpacing: -1, whiteSpace: "nowrap", WebkitTextStroke: `6px ${INK}`, paintOrder: "stroke fill", textShadow: SHADOW }}>
        Worth it?
      </div>
      <Finish vignette={0.3} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------- composition

export const ep02ThumbSchema = z.object({
  variant: z.enum(["fourdays", "fourdays_climber", "samehour", "sixmetres", "fourdays_portrait", "sixmetres_photo"]),
  // Date on the notification card. Her post went up on 23 Sep 2022 (S59 "posted Friday", S34);
  // the turnaround itself was 22 Sep.
  cardDate: z.string(),
  climberImage: z.string(),
  climberExists: z.boolean(),
});
export type Ep02ThumbProps = z.infer<typeof ep02ThumbSchema>;

export const ep02ThumbDefaults: Omit<Ep02ThumbProps, "variant"> = {
  cardDate: "23 SEP",
  climberImage: "episodes/02/thumbs/goggle_climber.jpg",
  climberExists: false,
};

// Swap the climber placeholder for the real file as soon as it exists.
export const ep02ThumbMetadata: CalculateMetadataFunction<Ep02ThumbProps> = async ({ props }) => {
  if (props.variant === "fourdays_portrait") {
    // D: "climberExists" doubles as "the AI right side (D_right.jpg) exists"
    let ok = false;
    try {
      ok = (await fetch(staticFile(D_RIGHT.file), { method: "HEAD" })).ok;
    } catch {
      ok = false;
    }
    return { props: { ...props, climberExists: ok } };
  }
  if (props.variant !== "fourdays_climber") return {};
  let exists = false;
  try {
    const res = await fetch(staticFile(props.climberImage), { method: "HEAD" });
    exists = res.ok;
  } catch {
    exists = false;
  }
  return { props: { ...props, climberExists: exists } };
};

export const Ep02Thumb: React.FC<Ep02ThumbProps> = ({ variant, cardDate, climberImage, climberExists }) => {
  if (variant === "samehour") return <SameHour />;
  if (variant === "sixmetres") return <SixMetres />;
  if (variant === "fourdays_portrait") return <FourDaysPortrait date={cardDate} aiRight={climberExists} />;
  if (variant === "sixmetres_photo") return <SixMetresPhoto />;
  if (variant === "fourdays_climber" && climberExists) return <FourDaysClimber date={cardDate} src={climberImage} />;
  return (
    <FourDays
      date={cardDate}
      climber={variant === "fourdays_climber"}
      climberSrc={climberImage}
      climberExists={climberExists}
    />
  );
};
