import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import {
  Grain,
  Kicker,
  NightSky,
  RidgeSilhouette,
  Spindrift,
  Vignette,
} from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
  SAFE,
} from "../brand/theme";

// ---------------------------------------------------------------------------
// End screen background (20 s). YouTube's end-screen elements are added in
// YouTube Studio on top of these clear areas; turn `showGuides` on to align.
// ---------------------------------------------------------------------------

// Creator 8 Dec (ep04): YouTube's subscribe element is bigger than the old 220 px circle and can't be scaled, and the
// player's own bar covers the bottom ~100 px. So: smaller video boxes (labels clear of the brand rule); a 320 px circle
// below them that ends at y=960.
export const END_SLOTS = {
  left: { x: 200, y: 285, w: 608, h: 342 },
  right: { x: 1112, y: 285, w: 608, h: 342 },
  subscribe: { cx: 960, cy: 800, r: 160 },
};

export const endScreenSchema = z.object({
  brand: z.string(),
  leftLabel: z.string(),
  rightLabel: z.string(),
  rightTitle: z.string(),
  showGuides: z.boolean(),
});

export type EndScreenProps = z.infer<typeof endScreenSchema>;

export const EndScreen: React.FC<EndScreenProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = interpolate(frame, [0, 1.2 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const glow = 0.6 + 0.4 * Math.sin(frame / 20);
  const { left, right, subscribe } = END_SLOTS;
  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.night,
        fontFamily: DATA_FONT,
        overflow: "hidden",
      }}
    >
      <NightSky />
      <Spindrift count={70} opacity={0.4} />
      <RidgeSilhouette opacity={0.85} />
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: SAFE.y + 10,
          textAlign: "center",
          opacity: enter,
        }}
      >
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 58,
            letterSpacing: 14,
            color: COLORS.ice,
          }}
        >
          {p.brand}
        </div>
        <div
          style={{
            height: 4,
            width: 420 * enter,
            margin: "16px auto 0",
            backgroundColor: COLORS.amber,
            boxShadow: `0 0 ${14 + 10 * glow}px ${COLORS.amber}`,
          }}
        />
      </div>
      {/* Labels sit ABOVE the slots, never inside them. */}
      <div
        style={{
          position: "absolute",
          left: left.x,
          top: left.y - 58,
          opacity: enter,
        }}
      >
        <Kicker
          text={p.leftLabel}
          color={COLORS.iceDim}
          style={{ fontSize: 26, letterSpacing: 6 }}
        />
      </div>
      <div
        style={{
          position: "absolute",
          left: right.x,
          width: right.w,
          top: right.y - (p.rightTitle ? 96 : 58),
          opacity: enter,
        }}
      >
        <Kicker
          text={p.rightLabel}
          style={{ fontSize: 26, letterSpacing: 6 }}
        />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontSize: 34,
            color: COLORS.ice,
            marginTop: 4,
            whiteSpace: "nowrap",
          }}
        >
          {p.rightTitle}
        </div>
      </div>
      {/* Soft frames hint where the videos will appear (also fine left visible). */}
      {[left, right].map((s, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: s.x,
            top: s.y,
            width: s.w,
            height: s.h,
            borderRadius: 8,
            border: `2px solid ${p.showGuides ? COLORS.red : "rgba(234,241,247,0.18)"}`,
            backgroundColor: "rgba(6,10,18,0.45)",
            opacity: enter,
          }}
        />
      ))}
      <div
        style={{
          position: "absolute",
          left: subscribe.cx - subscribe.r,
          top: subscribe.cy - subscribe.r,
          width: subscribe.r * 2,
          height: subscribe.r * 2,
          borderRadius: subscribe.r,
          border: `2px solid ${p.showGuides ? COLORS.red : "rgba(242,163,58,0.35)"}`,
          backgroundColor: "rgba(6,10,18,0.45)",
          opacity: enter,
        }}
      />
      <Vignette strength={0.6} />
      <Grain opacity={0.06} />
      <AbsoluteFill
        style={{
          backgroundColor: "#000",
          opacity: interpolate(frame, [0, 0.5 * fps], [1, 0], clamp),
        }}
      />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Open-loop lower third, on transparency. Use sparingly before a mid-roll.
// ---------------------------------------------------------------------------

export const lowerThirdSchema = z.object({
  kicker: z.string(),
  text: z.string(),
  durationSeconds: z.number().min(3).max(15),
});

export type LowerThirdProps = z.infer<typeof lowerThirdSchema>;

export const LowerThird: React.FC<LowerThirdProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bar = interpolate(frame, [0, 0.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const txt = interpolate(frame, [0.4 * fps, 1.1 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const out = interpolate(
    frame,
    [durationInFrames - 0.7 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: SAFE.x + 40,
          bottom: SAFE.y + 40,
          display: "flex",
          alignItems: "stretch",
          opacity: out,
        }}
      >
        <div
          style={{
            width: 6,
            backgroundColor: COLORS.amber,
            scale: `1 ${bar}`,
            transformOrigin: "bottom",
            boxShadow: `0 0 16px ${COLORS.amber}`,
          }}
        />
        <div
          style={{
            padding: "16px 34px 18px 26px",
            background:
              "linear-gradient(90deg, rgba(6,10,18,0.82), rgba(6,10,18,0.0))",
            clipPath: `inset(0 ${100 - bar * 100}% 0 0)`,
          }}
        >
          <div
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: 24,
              letterSpacing: 7,
              color: COLORS.amber,
              opacity: txt,
            }}
          >
            {p.kicker.toUpperCase()}
          </div>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontVariantNumeric: "lining-nums",
              fontStyle: "italic",
              fontSize: 50,
              color: COLORS.ice,
              opacity: txt,
              translate: `${interpolate(txt, [0, 1], [-16, 0])}px 0px`,
              textShadow: "0 2px 10px rgba(0,0,0,0.7)",
              whiteSpace: "nowrap",
            }}
          >
            {p.text}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Thumbnail bases (1280x720 stills). Big type, one idea each, no faces.
// ---------------------------------------------------------------------------

export const thumbnailSchema = z.object({
  concept: z.enum(["watch", "headlamp", "split"]),
  // Words in `accent` are drawn in amber (or red for "headlamp").
  headline: z.string(),
  accent: z.string(),
  image: z.string(),
});

export type ThumbnailProps = z.infer<typeof thumbnailSchema>;

const Headline: React.FC<{
  text: string;
  accent: string;
  color: string;
  size: number;
  style?: React.CSSProperties;
}> = ({ text, accent, color, size, style }) => (
  <div
    style={{
      fontFamily: DATA_FONT,
      fontWeight: 800,
      fontSize: size,
      lineHeight: 0.92,
      letterSpacing: -3,
      color: COLORS.ice,
      textShadow: "0 6px 30px rgba(0,0,0,0.85), 0 2px 4px rgba(0,0,0,0.9)",
      ...style,
    }}
  >
    {text.split(" ").map((w, i) => (
      <span
        key={`${w}-${i}`}
        style={{ color: accent.split(" ").indexOf(w) >= 0 ? color : undefined }}
      >
        {w}{" "}
      </span>
    ))}
  </div>
);

// The summit sits at about (35%, 60%) of the photo; these crops frame it.
const Photo: React.FC<{
  src: string;
  filter: string;
  left: number;
  top: number;
  width: number;
}> = ({ src, filter, left, top, width }) => (
  <Img
    src={staticFile(src)}
    style={{ position: "absolute", left, top, width, filter }}
  />
);

export const Thumbnail: React.FC<ThumbnailProps> = (p) => {
  if (p.concept === "watch") return <ThumbWatch {...p} />;
  if (p.concept === "headlamp") return <ThumbHeadlamp {...p} />;
  return <ThumbSplit {...p} />;
};

const Watch: React.FC<{ size: number; hour: number; minute: number }> = ({
  size,
  hour,
  minute,
}) => {
  const r = size / 2;
  const hA = ((hour % 12) + minute / 60) * 30;
  const mA = minute * 6;
  return (
    <svg width={size} height={size} viewBox={`${-r} ${-r} ${size} ${size}`}>
      <defs>
        <radialGradient id="face" cx="40%" cy="35%">
          <stop offset="0" stopColor="#F4F7FA" />
          <stop offset="1" stopColor="#B9C7D6" />
        </radialGradient>
        <radialGradient id="frost" cx="50%" cy="50%">
          <stop offset="0.6" stopColor="#FFFFFF" stopOpacity={0} />
          <stop offset="1" stopColor="#FFFFFF" stopOpacity={0.55} />
        </radialGradient>
      </defs>
      <circle r={r - 4} fill="#1A2233" stroke="#4A5568" strokeWidth={8} />
      <circle r={r * 0.82} fill="url(#face)" />
      {new Array(12).fill(0).map((_, i) => {
        const a = (i * 30 * Math.PI) / 180;
        return (
          <line
            key={i}
            x1={Math.sin(a) * r * 0.66}
            y1={-Math.cos(a) * r * 0.66}
            x2={Math.sin(a) * r * 0.76}
            y2={-Math.cos(a) * r * 0.76}
            stroke="#1A2233"
            strokeWidth={i % 3 === 0 ? 10 : 5}
          />
        );
      })}
      {/* Red wedge: the time past the 1 pm rule. */}
      <path
        d={`M0 0 L${Math.sin(Math.PI / 6) * r * 0.8} ${-Math.cos(Math.PI / 6) * r * 0.8} A${r * 0.8} ${r * 0.8} 0 0 1 ${Math.sin((mA * Math.PI) / 180) * r * 0.8} ${-Math.cos((mA * Math.PI) / 180) * r * 0.8} Z`}
        fill={COLORS.red}
        opacity={0.35}
      />
      {/* The 1 pm mark in amber: the rule. */}
      <line
        x1={Math.sin(Math.PI / 6) * r * 0.46}
        y1={-Math.cos(Math.PI / 6) * r * 0.46}
        x2={Math.sin(Math.PI / 6) * r * 0.8}
        y2={-Math.cos(Math.PI / 6) * r * 0.8}
        stroke={COLORS.amber}
        strokeWidth={16}
        strokeLinecap="round"
      />
      <line
        x1={0}
        y1={0}
        x2={Math.sin((hA * Math.PI) / 180) * r * 0.36}
        y2={-Math.cos((hA * Math.PI) / 180) * r * 0.36}
        stroke="#1A2233"
        strokeWidth={20}
        strokeLinecap="round"
      />
      <line
        x1={0}
        y1={0}
        x2={Math.sin((mA * Math.PI) / 180) * r * 0.74}
        y2={-Math.cos((mA * Math.PI) / 180) * r * 0.74}
        stroke={COLORS.red}
        strokeWidth={10}
        strokeLinecap="round"
      />
      <circle r={14} fill="#1A2233" />
      <circle r={r * 0.82} fill="url(#frost)" />
    </svg>
  );
};

const ThumbWatch: React.FC<ThumbnailProps> = (p) => (
  <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
    <Photo
      src={p.image}
      left={-25}
      top={-525}
      width={1900}
      filter="brightness(0.7) contrast(1.2) saturate(0.75)"
    />
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(90deg, rgba(6,10,18,0.15) 0%, rgba(6,10,18,0.55) 55%, rgba(6,10,18,0.9) 100%)",
      }}
    />
    <div
      style={{
        position: "absolute",
        left: 40,
        top: 250,
        rotate: "-10deg",
        filter: "drop-shadow(0 20px 40px rgba(0,0,0,0.8))",
      }}
    >
      <Watch size={430} hour={2} minute={10} />
    </div>
    <Headline
      text={p.headline}
      accent={p.accent}
      color={COLORS.amber}
      size={190}
      style={{
        position: "absolute",
        right: 60,
        top: 140,
        width: 700,
        textAlign: "right",
      }}
    />
    <Vignette strength={0.7} />
  </AbsoluteFill>
);

const ThumbHeadlamp: React.FC<ThumbnailProps> = (p) => (
  <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
    {/* Dusk grade: warm low light on the ridge, navy sky. */}
    <Photo
      src={p.image}
      left={-200}
      top={-560}
      width={2000}
      filter="brightness(0.6) contrast(1.35) saturate(0.6) sepia(0.35) hue-rotate(-20deg)"
    />
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(180deg, rgba(10,18,40,0.75) 0%, rgba(10,18,40,0.1) 60%, rgba(40,20,10,0.25) 100%)",
        mixBlendMode: "multiply",
      }}
    />
    {/* Storm swallowing the right half: soft cloud masses, no texture tiles. */}
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(90deg, rgba(120,132,150,0) 40%, rgba(120,132,150,0.6) 62%, rgba(160,170,186,0.88) 100%)",
      }}
    />
    {[
      [880, 120, 520],
      [1120, 380, 640],
      [760, 560, 420],
      [1180, -60, 480],
    ].map(([x, y, d], i) => (
      <div
        key={i}
        style={{
          position: "absolute",
          left: x - d / 2,
          top: y - d / 2,
          width: d,
          height: d,
          borderRadius: d / 2,
          background:
            "radial-gradient(circle, rgba(205,212,224,0.7) 0%, rgba(205,212,224,0) 70%)",
        }}
      />
    ))}
    {/* One headlamp, high on the ridge just below the summit. */}
    <div
      style={{
        position: "absolute",
        left: 555,
        top: 317,
        width: 90,
        height: 90,
        borderRadius: 45,
        background:
          "radial-gradient(circle, rgba(255,240,200,0.95) 0%, rgba(255,210,140,0.45) 25%, rgba(255,200,120,0) 70%)",
      }}
    />
    <div
      style={{
        position: "absolute",
        left: 593,
        top: 355,
        width: 14,
        height: 14,
        borderRadius: 7,
        backgroundColor: "#FFF8E8",
      }}
    />
    <Headline
      text={p.headline}
      accent={p.accent}
      color={COLORS.red}
      size={200}
      style={{ position: "absolute", left: 50, bottom: 50, width: 900 }}
    />
    <Vignette strength={0.65} />
  </AbsoluteFill>
);

const ThumbSplit: React.FC<ThumbnailProps> = (p) => (
  <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
    <div
      style={{
        position: "absolute",
        left: 0,
        top: 0,
        width: 640,
        height: 720,
        overflow: "hidden",
      }}
    >
      <Photo
        src={p.image}
        left={-330}
        top={-520}
        width={1800}
        filter="contrast(1.15) saturate(1.25)"
      />
    </div>
    <div
      style={{
        position: "absolute",
        left: 640,
        top: 0,
        width: 640,
        height: 720,
        overflow: "hidden",
      }}
    >
      <Photo
        src={p.image}
        left={-970}
        top={-520}
        width={1800}
        filter="grayscale(0.85) brightness(1.15) contrast(0.7) blur(3px)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(196,205,217,0.9), rgba(96,108,126,0.85))",
        }}
      />
      {[
        [120, 160, 420],
        [480, 300, 520],
        [260, 560, 460],
      ].map(([x, y, d], i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: x - d / 2,
            top: y - d / 2,
            width: d,
            height: d,
            borderRadius: d / 2,
            background:
              "radial-gradient(circle, rgba(235,240,246,0.65) 0%, rgba(235,240,246,0) 70%)",
          }}
        />
      ))}
      {new Array(40).fill(0).map((_, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: ((i * 137) % 700) - 60,
            top: (i * 71) % 720,
            width: 60 + ((i * 37) % 120),
            height: 2,
            backgroundColor: `rgba(255,255,255,${0.25 + ((i * 13) % 40) / 100})`,
            rotate: "-18deg",
          }}
        />
      ))}
    </div>
    <div
      style={{
        position: "absolute",
        left: 636,
        top: 0,
        width: 8,
        height: 720,
        backgroundColor: COLORS.amber,
        boxShadow: `0 0 30px ${COLORS.amber}, 0 0 8px ${COLORS.amber}`,
      }}
    />
    <Headline
      text={p.headline}
      accent={p.accent}
      color={COLORS.amber}
      size={210}
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        bottom: 40,
        textAlign: "center",
      }}
    />
    <Vignette strength={0.5} />
  </AbsoluteFill>
);

// ---------------------------------------------------------------------------
// Footage label, on transparency: a quiet caption over stock or own footage
// ("Illustrative footage", a place name). Same position and type as SourceLine,
// with a short ice-white rule so it reads on bright snow as well as dark frames.
// ---------------------------------------------------------------------------

export const footageLabelSchema = z.object({
  text: z.string(),
  durationSeconds: z.number().min(2).max(30),
});

export type FootageLabelProps = z.infer<typeof footageLabelSchema>;

export const FootageLabel: React.FC<FootageLabelProps> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = interpolate(frame, [0.3 * fps, 1.0 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const out = interpolate(
    frame,
    [durationInFrames - 0.6 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: SAFE.x + 40,
          bottom: SAFE.y,
          display: "flex",
          alignItems: "center",
          gap: 16,
          opacity: inn * out,
          translate: `${interpolate(inn, [0, 1], [-10, 0])}px 0px`,
        }}
      >
        <div
          style={{
            width: 28 * inn,
            height: 2,
            backgroundColor: COLORS.iceDim,
            opacity: 0.85,
          }}
        />
        <div
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 400,
            fontSize: 26,
            letterSpacing: 0.6,
            color: COLORS.iceDim,
            textShadow:
              "0 1px 3px rgba(0,0,0,0.9), 0 0 18px rgba(6,10,18,0.85)",
            whiteSpace: "nowrap",
          }}
        >
          {text}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Subscribe tag, on transparency: a small, silent channel prompt in the story-
// clock look (thin amber rule, small caps, dark glass). Slides in from the right,
// the bell gives one small swing, then it slides out. Placed once per episode,
// top-right, clear of captions (bottom 18 %), "Reconstruction" (bottom-left) and
// research labels (bottom-right). The bell is drawn here: no logos, no
// platform marks.
// ---------------------------------------------------------------------------

export const subscribeTagSchema = z.object({
  line: z.string(),
  cta: z.string(),
});

export type SubscribeTagProps = z.infer<typeof subscribeTagSchema>;

const Bell: React.FC<{ size: number; color: string; swing: number }> = ({
  size,
  color,
  swing,
}) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    style={{ rotate: `${swing}deg`, transformOrigin: "50% 8%" }}
  >
    <path
      d="M12 3.2c-3.1 0-5.4 2.4-5.4 5.5v3.6c0 1.1-.5 2.2-1.3 3l-.9.9h15.2l-.9-.9c-.8-.8-1.3-1.9-1.3-3V8.7c0-3.1-2.3-5.5-5.4-5.5z"
      fill="none"
      stroke={color}
      strokeWidth={2}
      strokeLinejoin="round"
    />
    <path
      d="M9.8 18.6a2.3 2.3 0 0 0 4.4 0"
      fill="none"
      stroke={color}
      strokeWidth={2}
      strokeLinecap="round"
    />
    <circle cx={12} cy={2.4} r={1.1} fill={color} />
  </svg>
);

export const SubscribeTag: React.FC<SubscribeTagProps> = ({ line, cta }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const enter = interpolate(frame, [0, 0.7 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const exit = interpolate(
    frame,
    [durationInFrames - 0.6 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );
  const rule = interpolate(frame, [0.2 * fps, 0.9 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const pill = interpolate(frame, [0.6 * fps, 1.1 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  // One damped swing of the bell after the pill lands.
  const st = frame / fps - 1.2;
  const swing =
    st > 0 && st < 1.4 ? 16 * Math.exp(-3 * st) * Math.sin(st * 14) : 0;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          right: SAFE.x + 20,
          top: SAFE.y,
          display: "flex",
          flexDirection: "column",
          alignItems: "flex-end",
          gap: 14,
          padding: "18px 26px 18px 30px",
          borderRight: `5px solid ${COLORS.amber}`,
          borderRadius: 6,
          background:
            "linear-gradient(270deg, rgba(6,10,18,0.72), rgba(6,10,18,0.45))",
          opacity: enter * exit,
          translate: `${interpolate(enter * exit, [0, 1], [40, 0])}px 0px`,
          textShadow: "0 2px 8px rgba(0,0,0,0.6)",
        }}
      >
        <div
          style={{
            fontFamily: DATA_FONT,
            fontSize: 24,
            fontWeight: 600,
            letterSpacing: 5,
            textTransform: "uppercase",
            color: COLORS.iceDim,
            whiteSpace: "nowrap",
          }}
        >
          {line}
        </div>
        <div
          style={{
            width: 120 * rule,
            height: 2,
            backgroundColor: COLORS.amber,
            opacity: 0.85,
          }}
        />
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 16,
            opacity: pill,
            translate: `0px ${interpolate(pill, [0, 1], [8, 0])}px`,
          }}
        >
          <Bell size={34} color={COLORS.ice} swing={swing} />
          <div
            style={{
              fontFamily: DATA_FONT,
              fontSize: 22,
              fontWeight: 800,
              letterSpacing: 4,
              textTransform: "uppercase",
              color: COLORS.night,
              backgroundColor: COLORS.amber,
              borderRadius: 999,
              padding: "9px 24px 9px 28px",
              textShadow: "none",
            }}
          >
            {cta}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
