import React from "react";
import { AbsoluteFill, CalculateMetadataFunction, Composition, Folder, Freeze, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { caps, lerp, useT } from "../Ep05/kit";
import { ramp, reveal } from "../Ep04/style";
import { Big06, C6, Circle06, FrostClock, NineTicks, Place06, SpeedGap, Title06, Transcript06, TwoSeats } from "../Ep06/Graphics06";
import * as B06 from "../Ep06/Graphics06b";
import { ClipVideo } from "../Episode/shots";
import { EndScreen } from "../Extras/Extras";
import { END_AT, FPS, type Grade, type KB, makeCtx, parse, parseWords, type Pic, PLAN, type Row } from "./plan06";

// Episode 06 cut. "Ep06-Episode" is the picture; "Ep06-Check" adds a strip under it with the narration text, for review
// copies made before the voice exists. Media: public/episodes/06 (links; see episodes/06-air-florida-90/edit/README.md).
const B = "episodes/06/";
type Shot = { row: number; line: string; start: number; end: number; pic: Pic; missing?: string; tag?: string; shake: number; over: { c: string; p: Record<string, unknown> }[] };
export type Cut06 = { shots: Shot[]; seconds: number; estimated: boolean; audit: string[]; lines: (Row & { text: string })[] };
export type Props06 = { cut?: Cut06; check?: boolean };

const text = async (p: string) => {
  const r = await fetch(staticFile(p)).catch(() => null);
  return r && r.ok ? r.text() : null;
};

export const metadata06: CalculateMetadataFunction<Props06> = async ({ props }) => {
  const isCsv = (t: string | null) => (t && t.trim().startsWith("id,") ? t : null);
  const real = isCsv(await text(B + "voice/timeline_en_v1.csv"));
  const rows = parse((real ?? isCsv(await text(B + "voice/timeline_estimate.csv")))!);
  const words = Object.fromEntries((await text(B + "voice/lines_en.txt"))!.replace(/\r/g, "").split("\n").filter((l) => l.includes("|")).map((l) => [l.slice(0, l.indexOf("|")).trim(), l.slice(l.indexOf("|") + 1).trim()]));
  const spoken = real ? await text(B + "voice/words_en_v1.csv") : null;
  const x = makeCtx(rows, words, isCsv(spoken) ? parseWords(spoken!) : {});
  const f = (s: number) => Math.round(s * FPS) / FPS;
  const starts = PLAN.map((p) => f(p.at(x)));
  const stop = f(END_AT(x));
  const audit: string[] = [];
  const shots: Shot[] = [];
  for (let i = 0; i < PLAN.length; i++) {
    const p = PLAN[i];
    const start = starts[i], end = starts[i + 1] ?? stop, L = end - start;
    let pic = p.pic, missing: string | undefined;
    if (pic.kind === "real") {
      const r = await fetch(staticFile(`${B}clips/${pic.clip}.mp4`), { method: "HEAD" }).catch(() => null);
      if (!r || !r.ok || !(r.headers.get("content-type") ?? "").startsWith("video")) {
        missing = pic.clip;
        pic = pic.instead;
      }
    }
    const where = `#${i + 1} ${p.line}`;
    if (L <= 0) audit.push(`${where}: ends before it starts (${L.toFixed(2)} s)`);
    if (L < 0.9 && !p.quick) audit.push(`${where}: only ${L.toFixed(2)} s`);
    if (start < 30 ? L > 3.05 : start < 120 && L > 4.05) audit.push(`${where}: ${L.toFixed(2)} s is over the limit`);
    if ("in" in pic && !("freeze" in pic && pic.freeze !== undefined)) {
      const need = L * ("rate" in pic ? pic.rate ?? 1 : 1), have = pic.out - pic.in;
      if (need > have + 0.02) audit.push(`${where}: ${pic.clip} needs ${need.toFixed(2)} s, has ${have.toFixed(2)}`);
    }
    shots.push({ row: i + 1, line: p.line, start, end, pic, missing, tag: p.tag, shake: p.shake ?? 0, over: (p.over ?? []).map((o) => ({ c: o.c, p: o.p ? o.p(x, { start, end }) : {} })) });
  }
  const cut: Cut06 = { shots, seconds: stop, estimated: !real, audit, lines: Object.values(rows).filter((r) => r.start < stop).map((r) => ({ ...r, text: words[r.id] })) };
  return { durationInFrames: Math.round(stop * FPS), height: props.check ? 1200 : 1080, props: { ...props, cut } };
};

const GRADE: Record<Grade, string | undefined> = {
  none: undefined,
  cool: "saturate(0.42) hue-rotate(-8deg) brightness(0.9) contrast(1.08)",
  slush: "saturate(0.3) brightness(0.86) contrast(1.1)",
  back: "brightness(0.95) blur(3px)",
  dark: "brightness(0.6) blur(5px)",
};

const Said06: React.FC<{ text: string; time: string; at: number }> = ({ text: s, time, at }) => {
  const { frame, fps } = useT();
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: ramp(frame, fps, at, 0.3), background: "linear-gradient(0deg, rgba(3,7,13,0.85) 0%, rgba(3,7,13,0) 46%)" }} />
      <div style={{ position: "absolute", left: 170, bottom: 150, ...reveal(ramp(frame, fps, at, 0.3)) }}>
        <div style={caps(34, C6.light, 5)}>First officer<span style={{ color: C6.dim, marginLeft: 26, letterSpacing: 2 }}>{time}</span></div>
        <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 118, lineHeight: 1.1, marginTop: 10, color: "#fff", textShadow: "0 2px 12px rgba(0,0,0,0.9)" }}>“{s.replace(/'/g, "’")}”</div>
      </div>
    </AbsoluteFill>
  );
};
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const OVER: Record<string, React.FC<any>> = { Title06, Place06, FrostClock, Big06, Circle06, NineTicks, Transcript06, TwoSeats, SpeedGap, Said06, EndScreen, ...B06 };

// Scale about a point of the picture, never showing an edge.
const Frame: React.FC<{ kb?: KB; shake: number; children: React.ReactNode }> = ({ kb = [[1, 0.5, 0.5], [1.045, 0.5, 0.5]], shake, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  const u = interpolate(frame, [0, durationInFrames], [0, 1], clamp);
  const [a, b] = [kb[0], kb[1] ?? kb[0]];
  const k = shake * Math.exp((-frame / fps) * 2.2);
  const s = lerp(a[0], b[0], u) + (shake ? 0.025 : 0);
  const lim = (1 - 1 / s) / 2;
  const at = (v: number) => Math.max(0.5 - lim, Math.min(0.5 + lim, v));
  const cx = at(lerp(a[1], b[1], u) + k * 0.012 * Math.sin(frame * 2.1)), cy = at(lerp(a[2], b[2], u) + k * 0.016 * Math.cos(frame * 2.7));
  return <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(${(0.5 - cx * s) * 100}%, ${(0.5 - cy * s) * 100}%) scale(${s})` }}>{children}</AbsoluteFill>;
};

const Picture: React.FC<{ s: Shot }> = ({ s }) => {
  const p = s.pic;
  if (p.kind === "gfx") return null;
  if (p.kind === "photo")
    return (
      <Frame kb={p.kb} shake={0}><Img src={staticFile(`${B}photos/${p.file}`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: p.pos, filter: "saturate(0.55) brightness(0.9)" }} /></Frame>
    );
  const dir = p.kind === "ai" ? "flow/" : p.kind === "real" ? "clips/" : p.ring ? "ring/" : "d3/";
  const v = <ClipVideo src={staticFile(`${B}${dir}${p.clip}.mp4`)} trimBefore={Math.round(p.in * FPS)} playbackRate={p.kind === "real" ? 1 : p.rate ?? 1} />;
  // Real film is shown whole and untouched; only the black bars beside old 4:3 pictures are filled, with the same film, dark and out of focus.
  if (p.kind === "real" && p.edges) {
    const [l, r] = p.edges;
    const c = (l + r) / 2, s0 = 1.12 / (r - l);
    return (
      <AbsoluteFill style={{ background: "#05080D", overflow: "hidden" }}>
        <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(${(0.5 - c * s0) * 100}%, ${(0.5 - 0.5 * s0) * 100}%) scale(${s0})`, filter: "blur(26px) brightness(0.42) saturate(0.8)" }}>{v}</AbsoluteFill>
        <AbsoluteFill style={{ clipPath: `inset(0 ${(1 - r) * 100}% 0 ${l * 100}%)`, transform: `translateX(${(0.5 - c) * 100}%)` }}>{v}</AbsoluteFill>
      </AbsoluteFill>
    );
  }
  const still = p.kind === "d3" && p.freeze !== undefined;
  return (
    <Frame kb={p.kind === "real" ? [[1, 0.5, 0.5]] : p.kb} shake={s.shake}>
      <AbsoluteFill style={{ filter: p.kind === "real" ? undefined : GRADE[p.grade ?? "none"] }}>{still ? <Freeze frame={0}>{v}</Freeze> : v}</AbsoluteFill>
    </Frame>
  );
};

const Corner: React.FC<{ text: string; hold: number; right?: boolean }> = ({ text: s, hold, right }) => {
  const { t } = useT();
  const o = interpolate(t, [0, 0.12, hold - 0.3, hold], [0, 1, 1, 0], clamp);
  return <div style={{ position: "absolute", ...(right ? { right: 60 } : { left: 90 }), bottom: 62, padding: "8px 18px 9px", background: "rgba(4,8,14,0.5)", borderLeft: `3px solid ${C6.ice}`, fontFamily: DATA_FONT, fontWeight: 400, fontSize: 30, color: C6.ice, opacity: o }}>{s}</div>;
};
const tagOf = (s: Shot) => s.tag ?? (s.pic.kind === "ai" ? "Reconstruction" : s.pic.kind === "d3" && s.pic.freeze === undefined ? "Model, not to scale" : s.pic.kind === "real" ? s.pic.credit : s.pic.kind === "photo" ? s.pic.caption : "");

const Bar: React.FC<{ cut: Cut06 }> = ({ cut }) => {
  const t = useCurrentFrame() / FPS;
  const l = cut.lines.filter((r) => r.start <= t + 0.05).pop();
  const s = cut.shots.find((r) => t >= r.start && t < r.end);
  return (
    <div style={{ position: "absolute", left: 0, top: 1080, width: 1920, height: 120, background: "#101418", display: "flex", alignItems: "center", padding: "0 40px", gap: 30, fontFamily: DATA_FONT, boxSizing: "border-box" }}>
      <div style={{ flex: 1, fontSize: 34, lineHeight: 1.2, color: l && t <= l.end + 0.2 ? "#fff" : "#77818C" }}>{l?.text}</div>
      <div style={{ width: 430, fontSize: 24, lineHeight: 1.35, color: "#9AA6B2", textAlign: "right" }}>
        {`shot ${s?.row ?? ""} · ${s?.line ?? ""}${cut.estimated ? " · estimated timing" : ""}`}
        {s?.missing ? <div style={{ color: "#F2A33A" }}>stand-in: real film goes here</div> : null}
      </div>
    </div>
  );
};

export const Episode06: React.FC<Props06> = ({ cut, check }) => {
  if (!cut) return null;
  const f = (s: number) => Math.round(s * FPS);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, overflow: "hidden" }}>
          {cut.shots.map((s, i) => {
            const tag = tagOf(s);
            const L = s.end - s.start;
            // real film and photos keep their label for the whole shot
            const show = tag && (s.pic.kind === "real" || i === 0 || tagOf(cut.shots[i - 1]) !== tag);
            return (
              <Sequence key={s.row} from={f(s.start)} durationInFrames={f(s.end) - f(s.start)} name={`#${s.row} ${s.line}`}>
                <Picture s={s} />
                {s.over.map((o, k) => {
                  const C = OVER[o.c];
                  return <C key={k} {...o.p} />;
                })}
                {show ? <Corner text={tag} hold={L} right={s.pic.kind === "real"} /> : null}
              </Sequence>
            );
          })}
          <Vignette strength={0.38} force />
          <Grain opacity={0.045} force />
        </div>
      </EpisodeFinishContext.Provider>
      {check ? <Bar cut={cut} /> : null}
    </AbsoluteFill>
  );
};

export const Ep06Compositions: React.FC = () => (
  <Folder name="Ep06-AirFlorida90">
    <Composition id="Ep06-Episode" component={Episode06} fps={FPS} width={1920} height={1080} durationInFrames={4200} defaultProps={{ check: false }} calculateMetadata={metadata06} />
    <Composition id="Ep06-Check" component={Episode06} fps={FPS} width={1920} height={1200} durationInFrames={4200} defaultProps={{ check: true }} calculateMetadata={metadata06} />
  </Folder>
);
