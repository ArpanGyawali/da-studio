import React from "react";
import {
  AbsoluteFill,
  interpolate,
  Sequence,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import { CardShell, Kicker, SourceLine } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
} from "../brand/theme";

// Quote or statement card. Long quotes are split into pages (one per beat of
// narration); each page holds long enough to read at TV distance.

export const quoteCardSchema = z.object({
  // "typewriter": characters type on. "kinetic": words rise in.
  // "statement": no quotation marks (a narrated fact, not someone's words).
  style: z.enum(["typewriter", "kinetic", "statement"]),
  kicker: z.string(),
  pages: z.array(z.string()).min(1).max(5),
  // Exact substring to tint amber on whichever page contains it.
  emphasis: z.string(),
  attribution: z.string(),
  context: z.string(),
  sourceNote: z.string(),
  // Extra hold after the last page (seconds).
  holdSeconds: z.number().min(0).max(10),
  // Optional: start of each page in seconds from the card's start, to sync the pages
  // to the narration (the episode cut sets this). The last page then holds to the end.
  pageStarts: z.array(z.number().min(0)).optional(),
});

export type QuoteCardProps = z.infer<typeof quoteCardSchema>;

// Reading time per page: 1.6 s to appear, then ~13 characters a second.
export const pageSeconds = (text: string) =>
  Math.max(3.5, 1.6 + text.length / 13);

export const quoteDurationSeconds = (p: QuoteCardProps) =>
  p.pages.reduce((s, t) => s + pageSeconds(t), 0) + p.holdSeconds + 0.6;

export const QuoteCard: React.FC<QuoteCardProps> = (p) => {
  const { fps, durationInFrames } = useVideoConfig();
  const synced =
    p.pageStarts && p.pageStarts.length === p.pages.length
      ? p.pageStarts
      : null;
  let at = 0.3;
  return (
    <CardShell snow ridge={p.style === "statement"}>
      <Header kicker={p.kicker} />
      {p.pages.map((text, i) => {
        const isLast = i === p.pages.length - 1;
        const from = Math.round((synced ? synced[i] : at) * fps);
        const dur = synced
          ? Math.max(
              1,
              (isLast
                ? durationInFrames
                : Math.round(synced[i + 1] * fps)) - from,
            )
          : Math.round(
              (pageSeconds(text) + (isLast ? p.holdSeconds + 1 : 0)) * fps,
            );
        at += pageSeconds(text);
        return (
          <Sequence
            key={text}
            from={from}
            durationInFrames={dur}
            name={`Page ${i + 1}`}
            layout="none"
          >
            <Page
              text={text}
              style={p.style}
              emphasis={p.emphasis}
              fadeOut={!isLast}
              pageLabel={
                p.pages.length > 1 ? `${i + 1} / ${p.pages.length}` : ""
              }
            />
          </Sequence>
        );
      })}
      <Attribution attribution={p.attribution} context={p.context} />
      <SourceLine text={p.sourceNote} />
    </CardShell>
  );
};

const Header: React.FC<{ kicker: string }> = ({ kicker }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!kicker) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: 200,
        top: 130,
        opacity: interpolate(frame, [0, 0.6 * fps], [0, 1], clamp),
      }}
    >
      <Kicker text={kicker} />
    </div>
  );
};

const Attribution: React.FC<{ attribution: string; context: string }> = ({
  attribution,
  context,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div
      style={{
        position: "absolute",
        left: 200,
        right: 200,
        top: 800,
        fontFamily: DATA_FONT,
        opacity: interpolate(frame, [1.2 * fps, 2 * fps], [0, 1], clamp),
      }}
    >
      {attribution ? (
        <div style={{ fontSize: 36, fontWeight: 600, color: COLORS.ice }}>
          <span style={{ color: COLORS.amber }}>— </span>
          {attribution}
        </div>
      ) : null}
      {context ? (
        <div style={{ fontSize: 28, color: COLORS.slate, marginTop: 6 }}>
          {context}
        </div>
      ) : null}
    </div>
  );
};

const splitEmphasis = (text: string, emphasis: string) => {
  const i = emphasis ? text.indexOf(emphasis) : -1;
  if (i < 0) return [{ t: text, em: false }];
  return [
    { t: text.slice(0, i), em: false },
    { t: emphasis, em: true },
    { t: text.slice(i + emphasis.length), em: false },
  ];
};

const Page: React.FC<{
  text: string;
  style: QuoteCardProps["style"];
  emphasis: string;
  fadeOut: boolean;
  pageLabel: string;
}> = ({ text, style, emphasis, fadeOut, pageLabel }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const quoted = style !== "statement";
  const full = quoted ? `“${text}”` : text;
  const size =
    full.length > 140
      ? 58
      : full.length > 80
        ? 70
        : full.length > 40
          ? 84
          : 100;
  const out = fadeOut
    ? interpolate(
        frame,
        [durationInFrames - 0.4 * fps, durationInFrames],
        [1, 0],
        clamp,
      )
    : 1;
  const parts = splitEmphasis(full, emphasis);

  let body: React.ReactNode;
  if (style === "typewriter") {
    const n = Math.floor(
      interpolate(
        frame,
        [0, Math.min(full.length / 26, 3) * fps],
        [0, full.length],
        clamp,
      ),
    );
    let used = 0;
    body = (
      <>
        {parts.map((pt, i) => {
          const take = Math.max(0, Math.min(pt.t.length, n - used));
          used += pt.t.length;
          return (
            <span key={i} style={{ color: pt.em ? COLORS.amber : undefined }}>
              {pt.t.slice(0, take)}
              {/* Reserve the untyped text so the layout never reflows. */}
              <span style={{ opacity: 0 }}>{pt.t.slice(take)}</span>
            </span>
          );
        })}
      </>
    );
  } else {
    let w = 0;
    body = parts.map((pt, pi) =>
      pt.t.split(" ").map((word, wi) => {
        if (!word) return null;
        const at = (w++ * 0.07 + 0.1) * fps;
        const o = interpolate(frame, [at, at + 0.6 * fps], [0, 1], {
          ...clamp,
          easing: easeOut,
        });
        return (
          <span
            key={`${pi}-${wi}`}
            style={{
              display: "inline-block",
              marginRight: "0.26em",
              opacity: o,
              translate: `0px ${interpolate(o, [0, 1], [26, 0])}px`,
              color: pt.em ? COLORS.amber : undefined,
            }}
          >
            {word}
          </span>
        );
      }),
    );
  }

  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div
        style={{
          position: "absolute",
          left: 200,
          right: 200,
          top: 200,
          height: 580,
          display: "flex",
          alignItems: "center",
        }}
      >
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: quoted ? 400 : 700,
            fontStyle: quoted ? "italic" : "normal",
            fontSize: size,
            lineHeight: 1.22,
            color: COLORS.ice,
          }}
        >
          {body}
        </div>
      </div>
      {pageLabel ? (
        <div
          style={{
            position: "absolute",
            right: 200,
            top: 134,
            fontFamily: DATA_FONT,
            fontSize: 24,
            color: COLORS.slate,
            letterSpacing: 4,
          }}
        >
          {pageLabel}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
