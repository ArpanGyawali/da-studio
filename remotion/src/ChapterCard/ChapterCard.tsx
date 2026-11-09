import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { z } from "zod";
import { CardShell, Kicker } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
} from "../brand/theme";

// Devanagari glyphs for the language note ("Audio also in Hindi (हिंदी)"); Inter has none.
const { fontFamily: DEVANAGARI } = loadDevanagari("normal", { weights: ["500"], subsets: ["devanagari", "latin"] });

export const chapterCardSchema = z.object({
  // "chapter": numbered beat card. "lens": the research break. "title": episode title.
  variant: z.enum(["chapter", "lens", "title"]),
  kicker: z.string(),
  title: z.string(),
  subtitle: z.string(),
  // Optional quiet line under the subtitle (title variant), e.g. "Audio also in Hindi (हिंदी)".
  note: z.string().optional(),
  // Optional small line under the kicker rule (title variant), e.g. "Presents".
  presents: z.string().optional(),
  // Optional: when the note fades in (s). Default 2.6 s (episode 01); a short title card starts it earlier.
  noteAt: z.number().optional(),
  durationSeconds: z.number().min(2).max(15),
});

export type ChapterCardProps = z.infer<typeof chapterCardSchema>;

export const ChapterCard: React.FC<ChapterCardProps> = (p) => (
  <CardShell
    ridge={p.variant !== "lens"}
    snow
    tint={p.variant === "lens" ? "#0D1A2A" : undefined}
  >
    <ChapterContent {...p} />
  </CardShell>
);

const ChapterContent: React.FC<ChapterCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const line = interpolate(frame, [0.2 * fps, 1.3 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  // Slow push-in over the whole card.
  const push = interpolate(frame, [0, durationInFrames], [1, 1.04]);
  const words = p.title.split(" ");
  const isTitle = p.variant === "title";
  const titleSize = isTitle ? 150 : p.title.length > 16 ? 120 : 150;
  return (
    <AbsoluteFill
      style={{ alignItems: "center", justifyContent: "center", scale: push }}
    >
      <div style={{ textAlign: "center", maxWidth: 1600 }}>
        <Kicker
          text={p.kicker}
          style={{
            fontSize: 30,
            letterSpacing: 14,
            opacity: interpolate(frame, [0, 0.6 * fps], [0, 1], clamp),
          }}
        />
        <div
          style={{
            height: 4,
            width: 520 * line,
            margin: "26px auto 30px",
            backgroundColor: COLORS.amber,
            boxShadow: `0 0 18px ${COLORS.amber}88`,
          }}
        />
        {p.presents ? (
          <div
            style={{
              marginTop: -12,
              marginBottom: 22,
              fontFamily: DATA_FONT,
              fontWeight: 500,
              fontSize: 22,
              letterSpacing: 12,
              textTransform: "uppercase",
              color: COLORS.amber,
              opacity: interpolate(frame, [0.7 * fps, 1.3 * fps], [0, 0.8], clamp),
            }}
          >
            {p.presents}
          </div>
        ) : null}
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: titleSize,
            lineHeight: 1.02,
            color: COLORS.ice,
            letterSpacing: -1,
          }}
        >
          {words.map((w, i) => {
            const start = (0.5 + i * 0.12) * fps;
            const o = interpolate(frame, [start, start + 0.7 * fps], [0, 1], {
              ...clamp,
              easing: easeOut,
            });
            return (
              <span
                key={`${w}-${i}`}
                style={{
                  display: "inline-block",
                  opacity: o,
                  translate: `0px ${interpolate(o, [0, 1], [40, 0])}px`,
                  filter: `blur(${interpolate(o, [0, 1], [8, 0])}px)`,
                  marginRight: i < words.length - 1 ? "0.25em" : 0,
                }}
              >
                {w}
              </span>
            );
          })}
        </div>
        {p.subtitle ? (
          <div
            style={{
              marginTop: 30,
              fontFamily: p.variant === "lens" ? DISPLAY_FONT : DATA_FONT,
              fontStyle: p.variant === "lens" ? "italic" : "normal",
              fontSize: p.variant === "lens" ? 46 : 40,
              color: COLORS.iceDim,
              letterSpacing: isTitle ? 10 : 0,
              textTransform: isTitle ? "uppercase" : "none",
              opacity: interpolate(
                frame,
                [1.3 * fps, 2.1 * fps],
                [0, 1],
                clamp,
              ),
            }}
          >
            {p.subtitle}
          </div>
        ) : null}
        {p.note ? (
          <div
            style={{
              marginTop: 34,
              fontFamily: `${DATA_FONT}, ${DEVANAGARI}`,
              fontWeight: 500,
              fontSize: 30,
              letterSpacing: 2,
              color: COLORS.iceDim,
              opacity: interpolate(
                frame,
                [(p.noteAt ?? 2.6) * fps, ((p.noteAt ?? 2.6) + 0.7) * fps, 7.5 * fps, 8.3 * fps],
                [0, 0.85, 0.85, 0],
                clamp,
              ),
            }}
          >
            {p.note}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
