import React from "react";
import {
  AbsoluteFill,
  interpolate,
  random,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeInOut,
  easeOut,
  SAFE,
} from "../brand/theme";

// Transparent overlays for the episode cut: data and callouts drawn OVER footage,
// stills and AI clips instead of on black cards. Every time prop is in seconds from
// the overlay's own start (build_edl.py anchors them to spoken words). Each overlay
// brings its own legibility scrim and fades in/out over 0.4 s.

const PAL = {
  ice: COLORS.ice,
  amber: COLORS.amber,
  red: COLORS.red,
  cold: COLORS.cold,
  slate: COLORS.slate,
} as const;
type Pal = keyof typeof PAL;

const useEdge = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return interpolate(
    frame,
    [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1],
    [0, 1, 1, 0],
    clamp,
  );
};

const useIn = (at: number, secs = 0.5) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return interpolate(frame, [at * fps, (at + secs) * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
};

// Darkening for legibility: a uniform scrim plus a band where the text sits.
const Scrim: React.FC<{ amount: number; band?: "lower" | "center" | "none" }> = ({
  amount,
  band = "none",
}) => (
  <>
    <AbsoluteFill style={{ backgroundColor: `rgba(3,6,12,${amount})` }} />
    {band === "lower" ? (
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(3,6,12,0) 35%, rgba(3,6,12,0.82) 100%)",
        }}
      />
    ) : null}
    {band === "center" ? (
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 70% 45% at 50% 50%, rgba(3,6,12,0.6) 0%, rgba(3,6,12,0) 100%)",
        }}
      />
    ) : null}
  </>
);

const SHADOW = "0 2px 6px rgba(0,0,0,0.85), 0 8px 40px rgba(0,0,0,0.7)";

// ---------------------------------------------------------------------------
// Research label: ONE short attribution for a lens point, bottom-right (the
// bottom-left is kept for "Reconstruction" and footage captions).
// ---------------------------------------------------------------------------
export const ResearchLabel: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(
    frame,
    [0.3 * fps, 0.9 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1],
    [0, 1, 1, 0],
    clamp,
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          right: SAFE.x + 40,
          bottom: SAFE.y,
          fontFamily: DATA_FONT,
          fontSize: 26,
          letterSpacing: 0.6,
          color: COLORS.iceDim,
          opacity: o,
          textShadow: "0 1px 3px rgba(0,0,0,0.95), 0 0 16px rgba(6,10,18,0.9)",
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Stat overlay: one to three big figures side by side, each landing on its word.
// `value` counts up from 0; `display` shows fixed text instead (e.g. "9–10 AM").
// ---------------------------------------------------------------------------
type StatItem = {
  at: number;
  value?: number;
  display?: string;
  prefix?: string;
  suffix?: string;
  label: string;
  color?: Pal;
};

export const StatOverlay: React.FC<{
  kicker?: string;
  items: StatItem[];
  // "vs" draws a small "vs" between two items.
  joiner?: string;
  position?: "center" | "lower";
  scrim?: number;
}> = ({ kicker, items, joiner, position = "center", scrim = 0.35 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  const kIn = useIn(items.length ? Math.max(0, items[0].at - 0.3) : 0, 0.6);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      <Scrim amount={scrim} band={position === "lower" ? "lower" : "center"} />
      <AbsoluteFill
        style={{
          alignItems: "center",
          justifyContent: position === "lower" ? "flex-end" : "center",
          paddingBottom: position === "lower" ? 190 : 0,
        }}
      >
        {kicker ? (
          <div
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: 28,
              letterSpacing: 8,
              textTransform: "uppercase",
              color: COLORS.amber,
              marginBottom: 26,
              opacity: kIn,
              textShadow: SHADOW,
            }}
          >
            {kicker}
          </div>
        ) : null}
        <div style={{ display: "flex", alignItems: "flex-start", gap: 70 }}>
          {items.map((it, i) => {
            const a = interpolate(frame, [it.at * fps, (it.at + 0.35) * fps], [0, 1], {
              ...clamp,
              easing: easeOut,
            });
            const count = interpolate(
              frame,
              [it.at * fps, (it.at + 1.1) * fps],
              [0, 1],
              { ...clamp, easing: easeOut },
            );
            const txt =
              it.display ??
              `${it.prefix ?? ""}${Math.round((it.value ?? 0) * count).toLocaleString("en-US")}${it.suffix ?? ""}`;
            return (
              <React.Fragment key={i}>
                {i > 0 && joiner ? (
                  <div
                    style={{
                      alignSelf: "center",
                      fontFamily: DISPLAY_FONT,
                      fontStyle: "italic",
                      fontSize: 54,
                      color: COLORS.slate,
                      opacity: a,
                      textShadow: SHADOW,
                    }}
                  >
                    {joiner}
                  </div>
                ) : null}
                <div
                  style={{
                    textAlign: "center",
                    opacity: a,
                    translate: `0px ${interpolate(a, [0, 1], [24, 0])}px`,
                    minWidth: 420,
                  }}
                >
                  <div
                    style={{
                      fontFamily: DISPLAY_FONT,
                      fontVariantNumeric: "lining-nums tabular-nums",
                      fontWeight: 700,
                      fontSize: 168,
                      lineHeight: 1,
                      color: PAL[it.color ?? "ice"],
                      textShadow: SHADOW,
                    }}
                  >
                    {txt}
                  </div>
                  <div
                    style={{
                      marginTop: 16,
                      fontFamily: DATA_FONT,
                      fontSize: 36,
                      color: COLORS.iceDim,
                      maxWidth: 560,
                      marginLeft: "auto",
                      marginRight: "auto",
                      textShadow: SHADOW,
                    }}
                  >
                    {it.label}
                  </div>
                </div>
              </React.Fragment>
            );
          })}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Bars overlay: horizontal bars in the lower half of the frame, each growing on
// its word, over moving footage.
// ---------------------------------------------------------------------------
type Bar = {
  at: number;
  label: string;
  value: number;
  display: string;
  color: Pal;
};

export const BarsOverlay: React.FC<{
  kicker?: string;
  title?: string;
  bars: Bar[];
  max: number;
  scrim?: number;
}> = ({ kicker, title, bars, max, scrim = 0.25 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  const tIn = useIn(0.2, 0.7);
  const W = 1100;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      <Scrim amount={scrim} band="lower" />
      <div style={{ position: "absolute", left: 200, right: 200, top: 520 }}>
        {kicker ? (
          <div
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: 26,
              letterSpacing: 8,
              textTransform: "uppercase",
              color: COLORS.amber,
              opacity: tIn,
              textShadow: SHADOW,
            }}
          >
            {kicker}
          </div>
        ) : null}
        {title ? (
          <div
            style={{
              marginTop: 6,
              marginBottom: 26,
              fontFamily: DISPLAY_FONT,
              fontWeight: 700,
              fontSize: 54,
              color: COLORS.ice,
              opacity: tIn,
              textShadow: SHADOW,
            }}
          >
            {title}
          </div>
        ) : null}
        {bars.map((b, i) => {
          const g = interpolate(frame, [b.at * fps, (b.at + 1.0) * fps], [0, 1], {
            ...clamp,
            easing: easeOut,
          });
          const shown = interpolate(frame, [b.at * fps, (b.at + 0.3) * fps], [0, 1], clamp);
          return (
            <div key={i} style={{ marginTop: 22, opacity: shown }}>
              <div
                style={{
                  fontFamily: DATA_FONT,
                  fontSize: 32,
                  color: COLORS.iceDim,
                  textShadow: SHADOW,
                }}
              >
                {b.label}
              </div>
              <div style={{ display: "flex", alignItems: "center", gap: 28, marginTop: 8 }}>
                <div
                  style={{
                    width: (W * b.value * g) / max,
                    height: 46,
                    borderRadius: 4,
                    backgroundColor: PAL[b.color],
                    boxShadow: `0 0 24px ${PAL[b.color]}66`,
                  }}
                />
                <div
                  style={{
                    fontFamily: DISPLAY_FONT,
                    fontVariantNumeric: "lining-nums",
                    fontWeight: 700,
                    fontSize: 72,
                    lineHeight: 1,
                    color: PAL[b.color],
                    opacity: g,
                    textShadow: SHADOW,
                  }}
                >
                  {b.display}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Oxygen HUD: a minimal callout on the cache, glitching red to the reported word,
// then the reveal line on its word.
// ---------------------------------------------------------------------------
export const OxygenHUD: React.FC<{
  calloutAt: number;
  callout: string;
  glitchAt: number;
  glitchText: string;
  attribution: string;
  revealAt: number;
  revealText: string;
}> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  const cIn = useIn(p.calloutAt, 0.6);
  const t = frame / fps;
  const g0 = p.glitchAt;
  const glitching = t >= g0 - 0.05 && t < g0 + 0.45;
  const red = t >= g0 + (glitching ? (random(`g-${frame}`) > 0.5 ? 0 : 0.45) : 0);
  const jx = glitching ? (random(`gx-${frame}`) - 0.5) * 26 : 0;
  const jy = glitching ? (random(`gy-${frame}`) - 0.5) * 8 : 0;
  const flash = glitching && random(`gf-${frame}`) > 0.6 ? 0.18 : 0;
  const aIn = useIn(g0 + 0.5, 0.6);
  const rIn = useIn(p.revealAt, 0.35);
  // The callout dims when the reveal lands so "They weren't." owns the frame.
  const dim = interpolate(t, [p.revealAt - 0.2, p.revealAt + 0.3], [1, 0.8], clamp);
  const col = red ? COLORS.red : COLORS.amber;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      <Scrim amount={0.18 + 0.3 * rIn} band="none" />
      <AbsoluteFill style={{ backgroundColor: COLORS.red, opacity: flash }} />
      <div
        style={{
          position: "absolute",
          left: 200,
          top: 360,
          opacity: cIn * dim,
          translate: `${jx}px ${jy}px`,
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <div
            style={{
              width: 16,
              height: 16,
              borderRadius: 8,
              backgroundColor: col,
              boxShadow: `0 0 16px ${col}`,
            }}
          />
          <div
            style={{
              padding: "14px 26px",
              border: `2px solid ${col}`,
              borderRadius: 6,
              backgroundColor: "rgba(6,10,18,0.62)",
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: 40,
              letterSpacing: 4,
              color: col,
              textShadow: glitching ? `${-jx / 3}px 0 ${COLORS.cold}` : undefined,
              whiteSpace: "nowrap",
            }}
          >
            {red ? p.glitchText : p.callout}
          </div>
        </div>
        <div
          style={{
            marginTop: 14,
            marginLeft: 34,
            fontFamily: DATA_FONT,
            fontSize: 28,
            color: COLORS.iceDim,
            opacity: aIn,
            textShadow: SHADOW,
          }}
        >
          {p.attribution}
        </div>
      </div>
      <AbsoluteFill
        style={{ alignItems: "center", justifyContent: "center", paddingTop: 260 }}
      >
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontWeight: 700,
            fontSize: 150,
            color: COLORS.ice,
            opacity: rIn,
            scale: String(interpolate(rIn, [0, 1], [1.1, 1])),
            textShadow: SHADOW,
          }}
        >
          {p.revealText}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Hypothermia overlay: Swiss stages III and IV, then a heart trace that slows.
// Educational illustration (the description says so); no treatment content.
// ---------------------------------------------------------------------------
export const HypoOverlay: React.FC<{
  kicker: string;
  stages: { at: number; numeral: string; text: string }[];
  // The trace appears at ecgAt and slows over the next few seconds.
  ecgAt: number;
  ecgFigure: string;
  ecgText: string;
  // Stages fade back when the trace lands (one idea on screen at a time).
  stagesOut?: number;
}> = (p) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const edge = useEdge();
  const t = frame / fps;
  const eIn = useIn(p.ecgAt, 0.6);
  const sOut = p.stagesOut
    ? interpolate(t, [p.stagesOut, p.stagesOut + 0.5], [1, 0], clamp)
    : 1;
  const kIn = useIn(Math.max(0, (p.stages[0]?.at ?? 0) - 0.3), 0.6);
  // ECG: beat period stretches from 0.8 s to 1.6 s (half the rate).
  const slow = interpolate(t, [p.ecgAt + 0.8, p.ecgAt + 5], [0, 1], {
    ...clamp,
    easing: easeInOut,
  });
  const period = 0.8 + 0.8 * slow;
  const pts: string[] = [];
  const W = width - 400;
  const span = 4.5; // seconds visible across the trace
  for (let i = 0; i <= 300; i++) {
    const x = (i / 300) * W;
    const tt = t - span + (i / 300) * span;
    const ph = ((tt % period) + period) % period;
    let y = 0;
    if (ph < 0.06) y = -10 * Math.sin((ph / 0.06) * Math.PI);
    else if (ph > 0.12 && ph < 0.16) y = 12;
    else if (ph >= 0.16 && ph < 0.2) y = -110 * Math.sin(((ph - 0.16) / 0.04) * Math.PI);
    else if (ph >= 0.2 && ph < 0.24) y = 24;
    else if (ph > 0.36 && ph < 0.5) y = -18 * Math.sin(((ph - 0.36) / 0.14) * Math.PI);
    const visible = tt >= p.ecgAt;
    pts.push(`${x.toFixed(1)},${visible ? y.toFixed(1) : 0}`);
  }
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      <Scrim amount={0.38} band="lower" />
      <div
        style={{
          position: "absolute",
          left: 200,
          top: 150,
          fontFamily: DATA_FONT,
          fontWeight: 600,
          fontSize: 28,
          letterSpacing: 8,
          textTransform: "uppercase",
          color: COLORS.amber,
          opacity: kIn,
          textShadow: SHADOW,
        }}
      >
        {p.kicker}
      </div>
      <div
        style={{
          position: "absolute",
          left: 200,
          right: 200,
          top: 240,
          display: "flex",
          gap: 60,
          opacity: sOut,
        }}
      >
        {p.stages.map((s) => {
          const a = interpolate(frame, [s.at * fps, (s.at + 0.5) * fps], [0, 1], {
            ...clamp,
            easing: easeOut,
          });
          return (
            <div
              key={s.numeral}
              style={{
                flex: 1,
                opacity: a,
                translate: `0px ${interpolate(a, [0, 1], [20, 0])}px`,
                borderLeft: `4px solid ${COLORS.cold}`,
                paddingLeft: 28,
              }}
            >
              <div
                style={{
                  fontFamily: DISPLAY_FONT,
                  fontWeight: 700,
                  fontSize: 120,
                  lineHeight: 1,
                  color: COLORS.ice,
                  textShadow: SHADOW,
                }}
              >
                {s.numeral}
              </div>
              <div
                style={{
                  marginTop: 10,
                  fontFamily: DATA_FONT,
                  fontSize: 40,
                  lineHeight: 1.25,
                  color: COLORS.iceDim,
                  textShadow: SHADOW,
                }}
              >
                {s.text}
              </div>
            </div>
          );
        })}
      </div>
      <div
        style={{
          position: "absolute",
          left: 200,
          top: 540,
          opacity: eIn,
        }}
      >
        <svg width={W} height={240} viewBox={`0 -130 ${W} 240`}>
          <polyline
            points={pts.join(" ")}
            fill="none"
            stroke={COLORS.red}
            strokeWidth={5}
            strokeLinejoin="round"
            style={{ filter: `drop-shadow(0 0 10px ${COLORS.red})` }}
          />
        </svg>
        <div style={{ display: "flex", alignItems: "baseline", gap: 26, marginTop: 4 }}>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontWeight: 700,
              fontSize: 84,
              color: COLORS.red,
              textShadow: SHADOW,
            }}
          >
            {p.ecgFigure}
          </div>
          <div
            style={{
              fontFamily: DATA_FONT,
              fontSize: 38,
              color: COLORS.iceDim,
              textShadow: SHADOW,
            }}
          >
            {p.ecgText}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
