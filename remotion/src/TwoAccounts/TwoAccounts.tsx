import React from "react";
import {
  AbsoluteFill,
  interpolate,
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

// Two accounts of the same moment, side by side, with the amber line between
// them. Neither side is ruled on: the footer states what is agreed, if anything.

const account = z.object({
  who: z.string(),
  // e.g. "Letter to Outside, Aug 1996" or "As reported by Krakauer"
  where: z.string(),
  text: z.string(),
  // true = verbatim words (shown in quotation marks); false = paraphrase.
  verbatim: z.boolean(),
});

export const twoAccountsSchema = z.object({
  kicker: z.string(),
  question: z.string(),
  left: account,
  right: account,
  footer: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(4).max(40),
  // "split": a clean split screen: name in caps over a few words in large serif,
  // no source line, no paraphrase tag (use only with verbatim words).
  variant: z.enum(["paragraphs", "split"]).optional(),
});

export type TwoAccountsProps = z.infer<typeof twoAccountsSchema>;

export const TwoAccounts: React.FC<TwoAccountsProps> = (p) => (
  <CardShell snow={false}>
    <Content {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const Content: React.FC<TwoAccountsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const line = interpolate(frame, [0.3 * fps, 1.3 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const total = durationInFrames / fps;
  const leftAt = 0.8;
  const rightAt = Math.min(total * 0.38, 7);
  const footAt = Math.min(total * 0.72, rightAt + 5);
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div
        style={{
          position: "absolute",
          left: 160,
          right: 160,
          top: 100,
          textAlign: "center",
        }}
      >
        <Kicker text={p.kicker} style={{ opacity: line }} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 56,
            color: COLORS.ice,
            marginTop: 10,
            opacity: line,
          }}
        >
          {p.question}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 958,
          top: 300,
          width: 4,
          height: 520 * line,
          backgroundColor: COLORS.amber,
          boxShadow: `0 0 18px ${COLORS.amber}88`,
        }}
      />
      <Side a={p.left} at={leftAt} side="left" split={p.variant === "split"} />
      <Side
        a={p.right}
        at={rightAt}
        side="right"
        split={p.variant === "split"}
      />
      <div
        style={{
          position: "absolute",
          left: 200,
          right: 200,
          top: 850,
          textAlign: "center",
          fontSize: 34,
          color: COLORS.iceDim,
          opacity: interpolate(
            frame,
            [footAt * fps, (footAt + 0.8) * fps],
            [0, 1],
            clamp,
          ),
        }}
      >
        {p.footer}
      </div>
    </AbsoluteFill>
  );
};

const Side: React.FC<{
  a: z.infer<typeof account>;
  at: number;
  side: "left" | "right";
  split?: boolean;
}> = ({ a, at, side, split }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [at * fps, (at + 0.9) * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  if (split) {
    return (
      <div
        style={{
          position: "absolute",
          top: 360,
          width: 720,
          [side === "left" ? "right" : "left"]: 1010,
          textAlign: side === "left" ? "right" : "left",
          opacity: o,
          translate: `${interpolate(o, [0, 1], [side === "left" ? -30 : 30, 0])}px 0px`,
        }}
      >
        <div
          style={{
            fontSize: 40,
            fontWeight: 700,
            letterSpacing: 8,
            color: COLORS.amber,
          }}
        >
          {a.who}
        </div>
        <div
          style={{
            marginTop: 26,
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: a.text.length > 34 ? 68 : 84,
            lineHeight: 1.12,
            color: COLORS.ice,
            textWrap: "balance",
          }}
        >
          {a.verbatim ? `“${a.text}”` : a.text}
        </div>
      </div>
    );
  }
  const long = a.text.length > 150;
  return (
    <div
      style={{
        position: "absolute",
        top: 310,
        width: 700,
        [side === "left" ? "right" : "left"]: 1000,
        textAlign: side === "left" ? "right" : "left",
        opacity: o,
        translate: `${interpolate(o, [0, 1], [side === "left" ? -30 : 30, 0])}px 0px`,
      }}
    >
      <div style={{ fontSize: 40, fontWeight: 800, color: COLORS.ice }}>
        {a.who}
      </div>
      <div
        style={{
          fontSize: 26,
          color: COLORS.slate,
          marginTop: 4,
          marginBottom: 22,
        }}
      >
        {a.where}
      </div>
      <div
        style={{
          fontFamily: DISPLAY_FONT,
          fontVariantNumeric: "lining-nums",
          fontStyle: a.verbatim ? "italic" : "normal",
          fontSize: long ? 36 : 44,
          lineHeight: 1.3,
          color: a.verbatim ? COLORS.ice : COLORS.iceDim,
        }}
      >
        {a.verbatim ? `“${a.text}”` : a.text}
      </div>
      {!a.verbatim ? (
        <div
          style={{
            fontSize: 22,
            color: COLORS.slate,
            marginTop: 12,
            letterSpacing: 3,
            textTransform: "uppercase",
          }}
        >
          Paraphrase
        </div>
      ) : null}
    </div>
  );
};
