import React from "react";
import {
  AbsoluteFill,
  interpolate,
  Loop,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
  SAFE,
} from "../brand/theme";
import { ClipVideo } from "./shots";
import type { Dip, KeyLineOverlay, KineticOverlay, NameOverlay } from "./types";

// All overlay times arrive in seconds relative to the overlay's own start.

// ---------------------------------------------------------------------------
// Key line: a few narration lines, big and sparse, in the brand serif; each word
// lands on its spoken time.
// ---------------------------------------------------------------------------
export const KeyLine: React.FC<{ o: KeyLineOverlay }> = ({ o }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const out = interpolate(
    frame,
    [durationInFrames - 0.6 * fps, durationInFrames],
    [1, 0],
    clamp,
  );
  const scrim = interpolate(frame, [0, 0.5 * fps], [0, 1], clamp) * out;
  const top =
    o.position === "center" ? 0 : o.position === "upper" ? -230 : 250;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse 70% 32% at 50% ${50 + (top / 1080) * 100}%, rgba(6,10,18,0.55) 0%, rgba(6,10,18,0) 100%)`,
          opacity: scrim,
        }}
      />
      <AbsoluteFill
        style={{
          alignItems: "center",
          justifyContent: "center",
          translate: `0px ${top}px`,
          opacity: out,
        }}
      >
        <div
          style={{
            maxWidth: 1500,
            textAlign: "center",
            textWrap: "balance",
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontStyle: o.italic ? "italic" : "normal",
            fontSize: o.size,
            lineHeight: 1.15,
            color: COLORS.ice,
            textShadow:
              "0 2px 4px rgba(0,0,0,0.85), 0 6px 34px rgba(0,0,0,0.75)",
          }}
        >
          {o.words.map((w, i) => {
            const at = w.at * fps;
            const a = interpolate(frame, [at - 2, at + 0.45 * fps], [0, 1], {
              ...clamp,
              easing: easeOut,
            });
            return (
              <span
                key={i}
                style={{
                  display: "inline-block",
                  marginRight: "0.24em",
                  opacity: a,
                  translate: `0px ${interpolate(a, [0, 1], [18, 0])}px`,
                }}
              >
                {w.text}
              </span>
            );
          })}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Kinetic typography for the cold open: each item punches, rises or types in on
// its word and leaves on its own out time.
// ---------------------------------------------------------------------------
const KCOL = {
  ice: COLORS.ice,
  amber: COLORS.amber,
  red: COLORS.red,
  slate: COLORS.slate,
};

export const Kinetic: React.FC<{ o: KineticOverlay }> = ({ o }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {o.scrim ? (
        <AbsoluteFill
          style={{
            backgroundColor: "rgba(3,5,10,1)",
            opacity: o.scrim * interpolate(frame, [0, 0.3 * fps], [0, 1], clamp),
          }}
        />
      ) : null}
      {o.items.map((it, i) => {
        const at = it.at * fps;
        const outAt = it.out * fps;
        const inn = interpolate(
          frame,
          [at - 1, at + (it.enter === "punch" ? 0.18 : 0.5) * fps],
          [0, 1],
          { ...clamp, easing: easeOut },
        );
        const leave = interpolate(frame, [outAt - 0.35 * fps, outAt], [1, 0], clamp);
        const shown =
          it.enter === "type"
            ? Math.floor(
                interpolate(
                  frame,
                  [at, at + Math.min(it.text.length / 22, 1.2) * fps],
                  [0, it.text.length],
                  clamp,
                ),
              )
            : it.text.length;
        const scale =
          it.enter === "punch" ? interpolate(inn, [0, 1], [1.18, 1]) : 1;
        const rise = it.enter === "rise" ? interpolate(inn, [0, 1], [24, 0]) : 0;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              top: it.y,
              textAlign: "center",
              fontFamily: it.font === "display" ? DISPLAY_FONT : DATA_FONT,
              fontVariantNumeric: "lining-nums tabular-nums",
              fontWeight: it.weight,
              fontSize: it.size,
              letterSpacing: it.spacing,
              lineHeight: 1,
              color: KCOL[it.color],
              opacity: (it.enter === "type" ? (frame >= at ? 1 : 0) : inn) * leave,
              scale: String(scale),
              translate: `0px ${rise}px`,
              textShadow: "0 3px 6px rgba(0,0,0,0.8), 0 8px 40px rgba(0,0,0,0.7)",
              whiteSpace: "pre",
            }}
          >
            {it.text.slice(0, shown)}
            <span style={{ opacity: 0 }}>{it.text.slice(shown)}</span>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Name lower third (text only, no photos): first mention of each person.
// Bottom-left, above the cards' source lines, inside the TV-safe area.
// ---------------------------------------------------------------------------
export const NameLowerThird: React.FC<{ o: NameOverlay }> = ({ o }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bar = interpolate(frame, [0, 0.5 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const txt = interpolate(frame, [0.25 * fps, 0.85 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const out = interpolate(
    frame,
    [durationInFrames - 0.5 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: SAFE.x + 40,
          bottom: SAFE.y + 64,
          display: "flex",
          alignItems: "stretch",
          opacity: out,
        }}
      >
        <div
          style={{
            width: 5,
            backgroundColor: COLORS.amber,
            scale: `1 ${bar}`,
            transformOrigin: "bottom",
            boxShadow: `0 0 14px ${COLORS.amber}`,
          }}
        />
        <div
          style={{
            padding: "12px 40px 14px 24px",
            background:
              "linear-gradient(90deg, rgba(6,10,18,0.78), rgba(6,10,18,0.5) 70%, rgba(6,10,18,0))",
            clipPath: `inset(0 ${100 - bar * 100}% 0 0)`,
          }}
        >
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontVariantNumeric: "lining-nums",
              fontWeight: 700,
              fontSize: 52,
              color: COLORS.ice,
              opacity: txt,
              translate: `${interpolate(txt, [0, 1], [-14, 0])}px 0px`,
              textShadow: "0 2px 10px rgba(0,0,0,0.7)",
              whiteSpace: "nowrap",
            }}
          >
            {o.name}
          </div>
          <div
            style={{
              marginTop: 4,
              fontFamily: DATA_FONT,
              fontWeight: 400,
              fontSize: 28,
              letterSpacing: 0.6,
              color: COLORS.iceDim,
              opacity: txt,
              whiteSpace: "nowrap",
              textShadow: "0 1px 4px rgba(0,0,0,0.8)",
            }}
          >
            {o.role}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Blizzard: white flakes on black, screen-blended over dark cards (loops).
// ---------------------------------------------------------------------------
export const Blizzard: React.FC<{ opacity: number }> = ({ opacity }) => {
  return (
    <AbsoluteFill style={{ mixBlendMode: "screen", opacity, pointerEvents: "none" }}>
      {/* 8.8 s seamless loop (264 frames at 30 fps). */}
      <Loop durationInFrames={264} layout="none">
        <ClipVideo
          src={staticFile("episodes/01/footage/blizzard_overlay.mp4")}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </Loop>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Dips to black (chapter changes and around mid-rolls), on the programme clock.
// ---------------------------------------------------------------------------
export const Dips: React.FC<{ dips: Dip[] }> = ({ dips }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  let o = 0;
  for (const d of dips) {
    if (t < d.at - d.out - 0.1 || t > d.at + d.hold + d.in + 0.1) continue;
    o = Math.max(
      o,
      interpolate(
        t,
        [
          d.at - Math.max(d.out, 0.001),
          d.at,
          d.at + Math.max(d.hold, 0.001) + 0.001,
          d.at + Math.max(d.hold, 0.001) + 0.002 + Math.max(d.in, 0.001),
        ],
        [0, 1, 1, 0],
        clamp,
      ),
    );
  }
  if (o <= 0) return null;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000", opacity: o, pointerEvents: "none" }} />
  );
};
