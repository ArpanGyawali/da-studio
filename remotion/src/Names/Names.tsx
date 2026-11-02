import React from "react";
import {
  AbsoluteFill,
  interpolate,
  Sequence,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import {
  CardShell,
  Grain,
  Kicker,
  SourceLine,
  Vignette,
} from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
} from "../brand/theme";

// ---------------------------------------------------------------------------
// Names, one at a time, white on black. Slow and plain: no music cues baked in.
// ---------------------------------------------------------------------------

export const namesOneByOneSchema = z.object({
  intro: z.string(),
  names: z.array(z.string()).min(1).max(20),
  perNameSeconds: z.number().min(1.5).max(8),
  closing: z.string(),
  sourceNote: z.string(),
  // "list": the names build up into one centred column and stay, so the full list
  // holds together at the end. `nameAt` (seconds from the card's start, one per
  // name) lands each name on its spoken word; a name's row is reserved even when
  // it lands after a later one. `header` is a quiet line above the list.
  layout: z.enum(["oneByOne", "list"]).optional(),
  nameAt: z.array(z.number().min(0)).optional(),
  header: z.string().optional(),
});

export type NamesOneByOneProps = z.infer<typeof namesOneByOneSchema>;

export const namesDurationSeconds = (p: NamesOneByOneProps) =>
  (p.intro ? 3 : 0) + p.names.length * p.perNameSeconds + (p.closing ? 4 : 1);

export const NamesOneByOne: React.FC<NamesOneByOneProps> = (p) => {
  const { fps } = useVideoConfig();
  if (p.layout === "list") return <NamesList {...p} />;
  const introS = p.intro ? 3 : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {p.intro ? (
        <Sequence
          durationInFrames={Math.round(introS * fps)}
          name="Intro"
          layout="none"
        >
          <Centered
            text={p.intro}
            size={44}
            color={COLORS.slate}
            serif={false}
          />
        </Sequence>
      ) : null}
      {p.names.map((n, i) => (
        <Sequence
          key={n}
          from={Math.round((introS + i * p.perNameSeconds) * fps)}
          durationInFrames={Math.round(p.perNameSeconds * fps)}
          name={n}
          layout="none"
        >
          <Centered text={n} size={96} color={COLORS.ice} serif />
        </Sequence>
      ))}
      {p.closing ? (
        <Sequence
          from={Math.round((introS + p.names.length * p.perNameSeconds) * fps)}
          name="Closing"
          layout="none"
        >
          <Centered
            text={p.closing}
            size={44}
            color={COLORS.slate}
            serif={false}
          />
        </Sequence>
      ) : null}
      <SourceLine text={p.sourceNote} color="#5A6676" delay={1} />
      <Vignette strength={0.5} />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};

// The list layout: white on black, one centred column, each name fading up in place.
const NamesList: React.FC<NamesOneByOneProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const n = p.names.length;
  // Kept above the bottom ~18 % of the frame, where YouTube draws captions.
  const rowH = n > 8 ? 64 : 76;
  const size = n > 8 ? 50 : 58;
  const top = 520 - (n * rowH) / 2 + (p.header ? 20 : 0);
  const out = interpolate(
    frame,
    [durationInFrames - 0.7 * fps, durationInFrames],
    [1, 0],
    clamp,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={{ opacity: out }}>
        {p.header ? (
          <div
            style={{
              position: "absolute",
              left: 160,
              right: 160,
              top: top - 96,
              textAlign: "center",
              opacity: interpolate(frame, [0.2 * fps, 1.2 * fps], [0, 1], clamp),
            }}
          >
            <Kicker
              text={p.header}
              color={COLORS.slate}
              style={{ fontSize: 26, letterSpacing: 8 }}
            />
          </div>
        ) : null}
        {p.names.map((name, i) => {
          const at =
            (p.nameAt && p.nameAt.length === n
              ? p.nameAt[i]
              : 0.6 + i * p.perNameSeconds) * fps;
          const o = interpolate(frame, [at, at + 1.0 * fps], [0, 1], {
            ...clamp,
            easing: easeOut,
          });
          return (
            <div
              key={name}
              style={{
                position: "absolute",
                left: 160,
                right: 160,
                top: top + i * rowH,
                height: rowH,
                lineHeight: `${rowH}px`,
                textAlign: "center",
                fontFamily: DISPLAY_FONT,
                fontVariantNumeric: "lining-nums",
                fontWeight: 400,
                fontSize: size,
                letterSpacing: 1,
                color: COLORS.ice,
                opacity: o,
                translate: `0px ${interpolate(o, [0, 1], [12, 0])}px`,
              }}
            >
              {name}
            </div>
          );
        })}
      </AbsoluteFill>
      <SourceLine text={p.sourceNote} color="#5A6676" delay={1} />
      <Vignette strength={0.5} />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};

const Centered: React.FC<{
  text: string;
  size: number;
  color: string;
  serif: boolean;
}> = ({ text, size, color, serif }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(
    frame,
    [0, 0.8 * fps, durationInFrames - 0.7 * fps, durationInFrames],
    [0, 1, 1, 0],
    {
      ...clamp,
      easing: easeOut,
    },
  );
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: serif ? DISPLAY_FONT : DATA_FONT,
          fontWeight: 400,
          fontSize: size,
          color,
          opacity: o,
          letterSpacing: serif ? 1 : 2,
          textAlign: "center",
          maxWidth: 1500,
          scale: interpolate(frame, [0, durationInFrames], [1, 1.03]),
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Closing roll: names appear one at a time into a list, then the credits roll.
// ---------------------------------------------------------------------------

const creditBlock = z.object({
  heading: z.string(),
  lines: z.array(z.string()),
});

export const sherpaRollSchema = z.object({
  header: z.string(),
  names: z.array(z.string()).min(1).max(20),
  perNameSeconds: z.number().min(0.8).max(6),
  closing: z.string(),
  closingHoldSeconds: z.number().min(1).max(15),
  credits: z.array(creditBlock),
  // Scroll speed of the credits, pixels per second.
  creditsSpeed: z.number().min(20).max(400),
  sourceNote: z.string(),
  // Optional: when each name appears (seconds from the card's start), to sync the
  // names to the narration; `closingAt` likewise for the closing line, and
  // `namesOnly` drops the credits roll (the episode cut sets these).
  nameAt: z.array(z.number().min(0)).optional(),
  closingAt: z.number().min(0).optional(),
  namesOnly: z.boolean().optional(),
});

export type SherpaRollProps = z.infer<typeof sherpaRollSchema>;

const CREDIT_LINE_H = 46;
const creditsHeight = (credits: SherpaRollProps["credits"]) =>
  credits.reduce((h, b) => h + 90 + b.lines.length * CREDIT_LINE_H + 50, 0);

export const sherpaRollDurationSeconds = (p: SherpaRollProps) =>
  2.5 +
  p.names.length * p.perNameSeconds +
  p.closingHoldSeconds +
  (creditsHeight(p.credits) + 1080) / p.creditsSpeed +
  1;

export const SherpaRoll: React.FC<SherpaRollProps> = (p) => {
  const { fps } = useVideoConfig();
  const { durationInFrames } = useVideoConfig();
  const namesEnd =
    2.5 + p.names.length * p.perNameSeconds + p.closingHoldSeconds;
  const namesFrames = p.namesOnly
    ? durationInFrames
    : Math.round(namesEnd * fps);
  return (
    <CardShell snow ridge={false}>
      <Sequence durationInFrames={namesFrames} name="Names" layout="none">
        <NameList {...p} />
      </Sequence>
      {p.namesOnly ? null : (
        <Sequence
          from={Math.round(namesEnd * fps)}
          name="Credits"
          layout="none"
        >
          <CreditsScroll credits={p.credits} speed={p.creditsSpeed} />
        </Sequence>
      )}
    </CardShell>
  );
};

const NameList: React.FC<SherpaRollProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const half = Math.ceil(p.names.length / 2);
  const out = interpolate(
    frame,
    [durationInFrames - 0.8 * fps, durationInFrames],
    [1, 0],
    clamp,
  );
  const closingAt =
    (p.closingAt ?? 2.5 + p.names.length * p.perNameSeconds) * fps;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div
        style={{
          position: "absolute",
          left: 160,
          right: 160,
          top: 120,
          textAlign: "center",
          opacity: interpolate(frame, [0, fps], [0, 1], clamp),
        }}
      >
        <Kicker text={p.header} style={{ fontSize: 30, letterSpacing: 8 }} />
      </div>
      {p.names.map((n, i) => {
        const col = i < half ? 0 : 1;
        const row = i < half ? i : i - half;
        const at =
          (p.nameAt && p.nameAt.length === p.names.length
            ? p.nameAt[i]
            : 2.5 + i * p.perNameSeconds) * fps;
        const o = interpolate(frame, [at, at + 1.1 * fps], [0, 1], {
          ...clamp,
          easing: easeOut,
        });
        return (
          <div
            key={n}
            style={{
              position: "absolute",
              top: 250 + row * 82,
              left: col === 0 ? 260 : 1010,
              width: 650,
              textAlign: col === 0 ? "right" : "left",
              fontFamily: DISPLAY_FONT,
              fontVariantNumeric: "lining-nums",
              fontSize: 56,
              color: COLORS.ice,
              opacity: o,
              translate: `0px ${interpolate(o, [0, 1], [14, 0])}px`,
            }}
          >
            {n}
          </div>
        );
      })}
      <div
        style={{
          position: "absolute",
          left: 957,
          top: 260,
          width: 6,
          height: half * 82 - 20,
          backgroundColor: COLORS.amber,
          opacity:
            0.85 * interpolate(frame, [1.5 * fps, 2.5 * fps], [0, 1], clamp),
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 160,
          right: 160,
          top: 260 + half * 82 + 30,
          textAlign: "center",
          fontFamily: DATA_FONT,
          fontSize: 40,
          color: COLORS.iceDim,
          opacity: interpolate(
            frame,
            [closingAt, closingAt + fps],
            [0, 1],
            clamp,
          ),
        }}
      >
        {p.closing}
      </div>
    </AbsoluteFill>
  );
};

const CreditsScroll: React.FC<{
  credits: SherpaRollProps["credits"];
  speed: number;
}> = ({ credits, speed }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const y = 1080 - (frame / fps) * speed;
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div
        style={{
          position: "absolute",
          left: 260,
          right: 260,
          top: y,
          textAlign: "center",
        }}
      >
        {credits.map((b) => (
          <div key={b.heading} style={{ marginBottom: 50 }}>
            <div
              style={{
                height: 90,
                display: "flex",
                alignItems: "flex-end",
                justifyContent: "center",
              }}
            >
              <Kicker
                text={b.heading}
                style={{ fontSize: 26, letterSpacing: 8, paddingBottom: 16 }}
              />
            </div>
            {b.lines.map((l) => (
              <div
                key={l}
                style={{
                  height: CREDIT_LINE_H,
                  fontSize: 28,
                  color: COLORS.iceDim,
                  lineHeight: `${CREDIT_LINE_H}px`,
                  whiteSpace: "nowrap",
                }}
              >
                {l}
              </div>
            ))}
          </div>
        ))}
      </div>
      {/* Soft fades at top and bottom keep the roll inside the safe area. */}
      <AbsoluteFill
        style={{
          background: `linear-gradient(180deg, ${COLORS.night} 0%, ${COLORS.night}00 14%, ${COLORS.night}00 86%, ${COLORS.night} 100%)`,
        }}
      />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Profile card: a name and a few sourced facts. No portrait (no licensed photos).
// ---------------------------------------------------------------------------

const fact = z.object({ label: z.string(), value: z.string() });

export const profileCardSchema = z.object({
  kicker: z.string(),
  name: z.string(),
  facts: z.array(fact).min(1).max(5),
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type ProfileCardProps = z.infer<typeof profileCardSchema>;

export const ProfileCard: React.FC<ProfileCardProps> = (p) => (
  <CardShell ridge snow>
    <ProfileContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const ProfileContent: React.FC<ProfileCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const line = interpolate(frame, [0.3 * fps, 1.2 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div style={{ position: "absolute", left: 200, top: 210, right: 200 }}>
        <Kicker text={p.kicker} style={{ opacity: line }} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 104,
            color: COLORS.ice,
            marginTop: 14,
            lineHeight: 1.05,
            opacity: line,
          }}
        >
          {p.name}
        </div>
        <div
          style={{
            height: 4,
            width: 600 * line,
            backgroundColor: COLORS.amber,
            margin: "30px 0 36px",
          }}
        />
        {p.facts.map((f, i) => {
          const at = (1.2 + i * 0.7) * fps;
          const o = interpolate(frame, [at, at + 0.7 * fps], [0, 1], {
            ...clamp,
            easing: easeOut,
          });
          return (
            <div
              key={f.label}
              style={{
                display: "flex",
                alignItems: "baseline",
                gap: 30,
                marginBottom: 18,
                opacity: o,
                translate: `${interpolate(o, [0, 1], [24, 0])}px 0px`,
              }}
            >
              <div
                style={{
                  width: 260,
                  fontSize: 26,
                  letterSpacing: 4,
                  textTransform: "uppercase",
                  color: COLORS.slate,
                }}
              >
                {f.label}
              </div>
              <div style={{ fontSize: 46, color: COLORS.ice }}>{f.value}</div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
