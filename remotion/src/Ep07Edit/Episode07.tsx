import React from "react";
import { AbsoluteFill, Audio, Composition, Folder, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT, FPS } from "../brand/theme";
import { ramp, reveal } from "../Ep04/style";
import { ClipVideo } from "../Episode/shots";
import { EndScreen } from "../Extras/Extras";
import cutJson from "./cut07.json";
import { B, Portrait, Title07, type W } from "./Graphics07";
import { ALL } from "./Graphics07c";

// Episode 07, Harry McNish. The cut is data: episodes/07-mcnish-endurance/edit/build_cut.py writes cut07.json from the shot list and
// the voice timing. "Ep07-Episode" is the picture alone. "Ep07-Check" adds the narration as sound and as a strip under the picture.
// tall photos: which part of the height is shown
const POS: Record<string, string> = { "21_shackleton": "50% 6%", "06_cat_b": "50% 28%", "19_grave": "50% 13%", "19_grave_cat": "50% 80%", s1919_076: "50% 0%" };
// only the photos whose licence asks for a name on screen
const CREDIT: Record<string, string> = { "19_grave": "Photo: Nigel Cross", "19_grave_cat": "Photo: Nigel Cross", "20_caird_today": "Photo: David Stanley · CC BY 2.0", "20_caird_wellcome": "Photo: Wellcome Collection · CC BY 4.0" };
type KB = [number, number, number][];
type Shot = { n: number; line: string; from: number; to: number; type: "A" | "R" | "M" | "G"; asset: string; k: number; say: string; in?: number; rate?: number; ok?: boolean; kb?: KB; clip?: string; w: W };
const cut = cutJson as unknown as { voice: string; frames: number; film: number; shots: Shot[]; lines: [string, number, number, string][] };

// Scale about a point of the picture, never showing an edge.
const Frame: React.FC<{ kb?: KB; children: React.ReactNode }> = ({ kb = [[1, 0.5, 0.5], [1.04, 0.5, 0.5]], children }) => {
  const f = useCurrentFrame();
  const { durationInFrames: n } = useVideoConfig();
  const u = interpolate(f, [0, n], [0, 1], clamp);
  const a = kb[0], b = kb[1] ?? kb[0];
  const s = a[0] + (b[0] - a[0]) * u, lim = (1 - 1 / s) / 2;
  const at = (v: number) => Math.max(0.5 - lim, Math.min(0.5 + lim, v));
  const cx = at(a[1] + (b[1] - a[1]) * u), cy = at(a[2] + (b[2] - a[2]) * u);
  return <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(${(0.5 - cx * s) * 100}%, ${(0.5 - cy * s) * 100}%) scale(${s})` }}>{children}</AbsoluteFill>;
};

const Todo: React.FC<{ s: Shot }> = ({ s }) => <AbsoluteFill style={{ background: "#2A3541", alignItems: "center", justifyContent: "center", fontFamily: DATA_FONT, fontSize: 44, color: "#C9D5E1" }}>{s.asset}: still to be made</AbsoluteFill>;

const Picture: React.FC<{ s: Shot }> = ({ s }) => {
  if (s.type === "G") {
    const C = ALL[s.asset];
    return C ? <C k={s.k} say={s.say} w={s.w} line={s.line} /> : <Todo s={s} />;
  }
  if (!s.ok) return <Todo s={s} />;
  if (s.asset === "04_mcnish_small") return <Portrait say={s.say} w={s.w} />;
  if (s.type === "R") return <Frame kb={s.kb}><Img src={staticFile(`${B}photos/${s.asset}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: POS[s.asset] ?? "50% 50%", filter: "contrast(1.05) sepia(0.08)" }} /></Frame>;
  return <Frame kb={s.kb}><ClipVideo src={staticFile(s.type === "M" ? `${B}d3/${s.clip}.mp4` : `${B}flow/${s.asset}.mp4`)} trimBefore={Math.round((s.in ?? 0) * FPS)} playbackRate={s.rate ?? 1} /></Frame>;
};

const Words: React.FC<{ s: Shot; tag: boolean }> = ({ s, tag }) => {
  const f = useCurrentFrame();
  const o = ramp(f, FPS, 0.3, 0.45);
  if (!s.say || s.type === "G" || s.asset === "04_mcnish_small") return null;
  const [a, ...rest] = s.say.split(" · ");
  const q = /^["“]/.test(a);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: interpolate(f, [4, 22], [0, 1], clamp), background: "linear-gradient(0deg, rgba(4,8,14,0.72) 0%, rgba(4,8,14,0) 40%)" }} />
      <div style={{ position: "absolute", left: 90, right: 120, bottom: tag ? 138 : 74, ...reveal(o) }}>
        <div style={{ fontFamily: q ? DISPLAY_FONT : DATA_FONT, fontWeight: q ? 700 : 800, fontSize: q ? 78 : 56, letterSpacing: q ? 0 : 3, lineHeight: 1.12, color: "#fff", textShadow: "0 2px 14px rgba(0,0,0,0.85)" }}>{q ? a.replace(/^["“]/, "“").replace(/["”]$/, "”").replace(/'/g, "’") : a}</div>
        {rest.length ? <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 36, letterSpacing: 2, marginTop: 10, color: "#D5DEE7" }}>{rest.join(" · ")}</div> : null}
      </div>
    </AbsoluteFill>
  );
};
const tagOf = (s: Shot) => (s.type === "A" ? "Reconstruction" : s.type === "M" ? "Model" : "");
const Tag: React.FC<{ text: string }> = ({ text }) => <div style={{ position: "absolute", left: 90, bottom: 62, padding: "8px 18px 9px", background: "rgba(4,8,14,0.55)", borderLeft: "3px solid #EAF1F7", fontFamily: DATA_FONT, fontSize: 30, color: "#EAF1F7" }}>{text}</div>;

const Bar: React.FC = () => {
  const f = useCurrentFrame();
  const l = cut.lines.filter((r) => r[1] <= f + 2).pop();
  const s = cut.shots.find((r) => f >= r.from && f < r.to);
  return (
    <div style={{ position: "absolute", left: 0, top: 1080, width: 1920, height: 120, background: "#101418", display: "flex", alignItems: "center", padding: "0 40px", gap: 30, fontFamily: DATA_FONT, boxSizing: "border-box" }}>
      <div style={{ flex: 1, fontSize: 34, lineHeight: 1.2, color: l && f <= l[2] + 6 ? "#fff" : "#77818C" }}>{l?.[3]}</div>
      <div style={{ width: 300, fontSize: 24, color: "#9AA6B2", textAlign: "right" }}>{`shot ${s?.n ?? ""} · ${s?.line ?? ""}`}</div>
    </div>
  );
};

export const Episode07: React.FC<{ check?: boolean }> = ({ check }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, overflow: "hidden" }}>
        {cut.shots.map((s) => (
          <Sequence key={s.n} from={s.from} durationInFrames={s.to - s.from} name={`#${s.n} ${s.line} ${s.asset}`}>
            <Picture s={s} />
            {s.line === "o25" && s.k === 3 ? <Sequence from={Math.max(0, s.to - s.from - 57)} name="title"><Title07 /></Sequence> : null}
            <Words s={s} tag={!!tagOf(s)} />
            {tagOf(s) ? <Tag text={tagOf(s)} /> : null}
            {CREDIT[s.asset] ? <div style={{ position: "absolute", right: 60, top: 48, padding: "6px 14px", background: "rgba(4,8,14,0.55)", fontFamily: DATA_FONT, fontSize: 30, color: "#EAF1F7" }}>{CREDIT[s.asset]}</div> : null}
          </Sequence>
        ))}
        <Sequence from={cut.film} name="end screen"><EndScreen brand="DECISION ALTITUDE" leftLabel="Watch next" rightLabel="Recommended for you" rightTitle="" showGuides={false} /></Sequence>
        <Vignette strength={0.32} force />
        <Grain opacity={0.05} force />
      </div>
    </EpisodeFinishContext.Provider>
    {check ? <Bar /> : null}
    {check ? <Audio src={staticFile(`${B}voice/ep07_en_${cut.voice}.wav`)} /> : null}
  </AbsoluteFill>
);

export const Ep07Compositions: React.FC = () => (
  <Folder name="Ep07-McNish">
    <Composition id="Ep07-Episode" component={Episode07} fps={FPS} width={1920} height={1080} durationInFrames={cut.frames} defaultProps={{ check: false }} />
    <Composition id="Ep07-Check" component={Episode07} fps={FPS} width={1920} height={1200} durationInFrames={cut.frames} defaultProps={{ check: true }} />
  </Folder>
);
