import React from "react";
import { AbsoluteFill, Img, interpolate, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { clamp, DATA_FONT, DISPLAY_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { Ep02LowerThird } from "./Cards";
import { Ep02Shell } from "./Shell";
import { E2, KICKER_STYLE, ramp, TYPE } from "./style";

// Lens breaks: the field-notebook layer. Cream paper, ink, one rust accent, a
// hand-drawn feel from thin rules. Viewers should feel "we have stepped out to think".
// Every lens frame carries ONE short research label, bottom-right (playbook §3).

const ResearchLabelInk: React.FC<{ text: string; at: number }> = ({ text, at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div style={{ position: "absolute", right: SAFE.x + 60, bottom: SAFE.y + 10, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.paperInk, opacity: ramp(frame, fps, at, 0.6) * 0.85, letterSpacing: 0.4 }}>
      {text}
    </div>
  );
};

export const lensTitleSchema = z.object({
  kicker: z.string(),
  question: z.string(),
  research: z.string(),
  researchAt: z.number(),
  durationSeconds: z.number().min(2).max(20),
});
export const LensTitle: React.FC<z.infer<typeof lensTitleSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = p.question.split(" ");
  const rule = ramp(frame, fps, 0.3, 1.2);
  return (
    <Ep02Shell ground="paper">
      <div style={{ position: "absolute", left: 230, top: 300, right: 220 }}>
        <div style={{ fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.paperInk }}>{p.kicker}</div>
        <div style={{ marginTop: 22, width: 220 * rule, height: 3, backgroundColor: E2.paperAccent }} />
        <div style={{ marginTop: 48, fontFamily: DISPLAY_ITALIC, fontSize: TYPE.title, lineHeight: 1.15, color: E2.paperInk, maxWidth: 1350 }}>
          {words.map((w, i) => {
            const o = ramp(frame, fps, 0.6 + i * 0.12, 0.6);
            return (
              <span key={i} style={{ opacity: o, display: "inline-block", translate: `0px ${interpolate(o, [0, 1], [10, 0])}px`, marginRight: "0.28em" }}>
                {w}
              </span>
            );
          })}
        </div>
      </div>
      <ResearchLabelInk text={p.research} at={p.researchAt} />
    </Ep02Shell>
  );
};

// McCammon 2004: seven obvious hazard signs were scored per accident; with a familiar
// slope and other people near, the best-trained parties walked past 3-4 more.
export const lensSignsSchema = z.object({
  kicker: z.string(),
  total: z.number().int().min(3).max(9),
  headline: z.string(),
  conditions: z.array(z.string()).max(3),
  conditionsAt: z.number(),
  extraMin: z.number().int(),
  extraMax: z.number().int(),
  extraAt: z.number(),
  extraLabel: z.string(),
  research: z.string(),
  durationSeconds: z.number().min(2).max(30),
});
export const LensSigns: React.FC<z.infer<typeof lensSignsSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const w = 150;
  const gap = 40;
  const left = (1920 - (p.total * w + (p.total - 1) * gap)) / 2;
  const ex = ramp(frame, fps, p.extraAt, 1.2);
  return (
    <Ep02Shell ground="paper">
      <div style={{ position: "absolute", left: 230, top: 120, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.paperInk }}>{p.kicker}</div>
      <div style={{ position: "absolute", left: 230, top: 180, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.display, color: E2.paperInk }}>{p.headline}</div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {new Array(p.total).fill(0).map((_, i) => {
          const x = left + i * (w + gap) + w / 2;
          const y = 520;
          const o = ramp(frame, fps, 0.6 + i * 0.18, 0.5);
          // Which triangles the extra signs fill: the first extraMax, the last of them dashed (3-4).
          const filled = i < p.extraMax && ex > 0;
          const isRange = i === p.extraMax - 1 && p.extraMax > p.extraMin;
          return (
            <g key={i} opacity={o}>
              <path d={`M ${x} ${y - 70} L ${x + 72} ${y + 56} L ${x - 72} ${y + 56} Z`} fill={filled ? E2.paperAccent : "none"} fillOpacity={filled ? (isRange ? 0.35 : 1) * ex : 0} stroke={E2.paperInk} strokeWidth={4} strokeLinejoin="round" strokeDasharray={isRange && filled ? "10 8" : undefined} />
              <line x1={x} y1={y - 22} x2={x} y2={y + 14} stroke={filled && !isRange ? E2.paper : E2.paperInk} strokeWidth={6} strokeLinecap="round" />
              <circle cx={x} cy={y + 34} r={4.5} fill={filled && !isRange ? E2.paper : E2.paperInk} />
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: 230, right: 230, top: 680, display: "flex", gap: 26, justifyContent: "center", opacity: ramp(frame, fps, p.conditionsAt, 0.7) }}>
        {p.conditions.map((c) => (
          <div key={c} style={{ fontFamily: DATA_FONT, fontSize: TYPE.body, color: E2.paperInk, border: `2px solid ${E2.paperInk}`, borderRadius: 40, padding: "10px 28px" }}>{c}</div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 800, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.display, color: E2.paperAccent, opacity: ex }}>
        {p.extraLabel}
      </div>
      <ResearchLabelInk text={p.research} at={0.6} />
    </Ep02Shell>
  );
};

// Westhoff et al. 2012: experience raised summit success; it did not change the odds of
// death. Drawn qualitatively (no numbers the narration does not say).
export const lensExperienceSchema = z.object({
  kicker: z.string(),
  headline: z.string(),
  leftTitle: z.string(),
  leftNote: z.string(),
  rightTitle: z.string(),
  rightNote: z.string(),
  axisLabel: z.string(),
  leftAt: z.number(),
  rightAt: z.number(),
  research: z.string(),
  footnote: z.string(),
  footnoteAt: z.number(),
  durationSeconds: z.number().min(2).max(30),
});
export const LensExperience: React.FC<z.infer<typeof lensExperienceSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const l = ramp(frame, fps, p.leftAt, 1.4);
  const r = ramp(frame, fps, p.rightAt, 1.4);
  const panel = (x: number, title: string, note: string, o: number, rising: boolean) => {
    const W = 620;
    const H = 330;
    const y0 = 760;
    const end = rising ? y0 - H * 0.78 : y0 - H * 0.38;
    const start = rising ? y0 - H * 0.28 : y0 - H * 0.38;
    return (
      <g>
        <line x1={x} y1={y0} x2={x + W} y2={y0} stroke={E2.paperInk} strokeWidth={3} />
        <line x1={x} y1={y0} x2={x} y2={y0 - H} stroke={E2.paperInk} strokeWidth={3} />
        <path d={`M ${x + 20} ${start} L ${x + 20 + (W - 40) * o} ${start + (end - start) * o}`} stroke={rising ? E2.paperAccent : E2.paperInk} strokeWidth={7} strokeLinecap="round" fill="none" />
        <text x={x} y={y0 - H - 40} fontFamily={DISPLAY_FONT} fontWeight={700} fontSize={TYPE.label + 4} fill={E2.paperInk}>{title}</text>
        <text x={x + W - 10} y={(rising ? end : start) - 26} textAnchor="end" fontFamily={DATA_FONT} fontSize={TYPE.body} fill={rising ? E2.paperAccent : E2.paperInk} opacity={o}>{note}</text>
        <text x={x + W} y={y0 + 50} textAnchor="end" fontFamily={DATA_FONT} fontSize={TYPE.small} fill={E2.paperInk}>{p.axisLabel} →</text>
      </g>
    );
  };
  return (
    <Ep02Shell ground="paper">
      <div style={{ position: "absolute", left: 230, top: 120, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.paperInk }}>{p.kicker}</div>
      <div style={{ position: "absolute", left: 230, top: 180, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.display, color: E2.paperInk }}>{p.headline}</div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {panel(260, p.leftTitle, p.leftNote, l, true)}
        {panel(1060, p.rightTitle, p.rightNote, r, false)}
      </svg>
      {p.footnote ? (
        <div style={{ position: "absolute", left: 230, bottom: SAFE.y + 10, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.paperInk, opacity: ramp(frame, fps, p.footnoteAt, 0.6) }}>{p.footnote}</div>
      ) : null}
      <ResearchLabelInk text={p.research} at={0.6} />
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// WEF archive treatment: her talk sits inside a thin passe-partout (93 % frame, soft
// edge, gentle warm-neutral grade) so archive reads apart from narration; never
// cropped. Lower third once (first WEF clip only). `src` = the WEF webm in public/,
// `trimBefore` = clip in-point (s). `still` = a frame for previews.
// ---------------------------------------------------------------------------
export const wefSchema = z.object({
  src: z.string(),
  still: z.string(),
  trimBefore: z.number().min(0),
  lowerThird: z.boolean(),
  name: z.string(),
  role: z.string(),
  punch: z.string(),
  punchAt: z.number(),
  durationSeconds: z.number().min(1).max(30),
});
export const WefFrame: React.FC<z.infer<typeof wefSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(frame, [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);
  const media = { width: "100%", height: "100%", objectFit: "contain" as const, filter: "saturate(0.82) contrast(1.04) brightness(0.96) sepia(0.06)" };
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink }}>
      <AbsoluteFill style={{ padding: "38px 67px", opacity: o }}>
        <div style={{ position: "relative", width: "100%", height: "100%", borderRadius: 6, overflow: "hidden", boxShadow: "0 0 0 1px rgba(169,184,198,0.18), 0 30px 80px rgba(0,0,0,0.6)" }}>
          {p.src ? <OffthreadVideo src={staticFile(p.src)} trimBefore={Math.round(p.trimBefore * fps)} style={media} /> : <Img src={staticFile(p.still)} style={media} />}
          <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 80% at 50% 50%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.45) 100%)" }} />
        </div>
      </AbsoluteFill>
      {p.lowerThird ? <Ep02LowerThird name={p.name} role={p.role} size="large" durationSeconds={p.durationSeconds} /> : null}
      {p.punch ? (
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,8,14,0) 55%, rgba(4,8,14,0.78) 100%)", opacity: ramp(frame, fps, p.punchAt - 0.2, 0.6) }} />
      ) : null}
      {p.punch ? (
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 150, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: TYPE.display, color: E2.white, opacity: ramp(frame, fps, p.punchAt, 0.6), textShadow: "0 2px 10px rgba(0,0,0,0.85)" }}>
          {"“"}{p.punch}{"”"}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
