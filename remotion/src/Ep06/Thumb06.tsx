import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { DATA_FONT } from "../brand/theme";

// Episode 06 thumbnails, 1920 x 1080. Plates are graded by episodes/06-air-florida-90/visuals/thumbs/make_plates.py
// (A, C, E: our own AI frames, illustrations; B: a real US Army Corps photograph, January 1982).
// The words stand IN the scene: `front` is the part of the picture that passes in front of them.
const { fontFamily: ANTON } = loadAnton("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: DEVA } = loadDevanagari("normal", { weights: ["900"], subsets: ["devanagari", "latin"] });

export type Line06 = { text: string; x: number; y: number; size: number; color?: string };
export type Thumb06Props = { plate: "A" | "B" | "C" | "E" | "G" | "H"; lines: Line06[]; stamp?: string | null; shade?: string; deva?: boolean };

const FRONT: Record<string, React.ReactNode> = {
  // ring and rope of plate A, in 1920 x 1080 pixels
  A: (
    <>
      <ellipse cx={1056} cy={624} rx={500} ry={264} transform="rotate(5 1056 624)" fill="#fff" />
      <path d="M1330 385 C1480 290 1650 190 1800 0" stroke="#fff" strokeWidth={19} fill="none" />
      <circle cx={1338} cy={388} r={40} fill="#fff" />
    </>
  ),
};

export const Thumb06: React.FC<Thumb06Props> = ({ plate, lines, stamp = "TRUE STORY · FLIGHT 90", shade, deva }) => {
  const src = staticFile(`episodes/06/thumbs/plate_${plate}.jpg`);
  const full: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: 1920, height: 1080 };
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      <Img src={src} style={full} />
      {shade ? <AbsoluteFill style={{ background: shade }} /> : null}
      {lines.map((l, i) => (
        <div
          key={i}
          lang={deva ? "hi" : undefined}
          style={{
            position: "absolute", left: l.x, top: l.y, fontFamily: deva ? DEVA : ANTON, fontWeight: deva ? 900 : 400, fontSize: l.size,
            lineHeight: deva ? 1.25 : 1, letterSpacing: deva ? 0 : -l.size * 0.008, whiteSpace: "nowrap", color: l.color ?? "#FBFCFD",
            filter: "drop-shadow(0 6px 5px rgba(0,0,0,0.55)) drop-shadow(0 0 34px rgba(0,6,14,0.75))",
          }}
        >
          {l.text}
        </div>
      ))}
      {FRONT[plate] && lines.length ? (
        <svg width={1920} height={1080} style={{ ...full, filter: "drop-shadow(0 -5px 13px rgba(0,8,18,0.8))", WebkitMaskImage: "linear-gradient(#000 44%, transparent 54%)", maskImage: "linear-gradient(#000 44%, transparent 54%)" }}>
          <defs>
            <filter id="soft"><feGaussianBlur stdDeviation="2.2" /></filter>
            {/* the same darkening as `shade` (top), so the part in front matches the picture behind it */}
            <linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#02080F" stopOpacity="0.55" /><stop offset="0.46" stopColor="#02080F" stopOpacity="0" /></linearGradient>
            <mask id="front"><g filter="url(#soft)">{FRONT[plate]}</g></mask>
          </defs>
          <g mask="url(#front)"><image href={src} width={1920} height={1080} />{shade ? <rect width={1920} height={1080} fill="url(#dark)" /> : null}</g>
        </svg>
      ) : null}
      {stamp ? (
        <div style={{ position: "absolute", left: 40, top: 36, background: "#D3131B", color: "#fff", fontFamily: DATA_FONT, fontWeight: 900, fontSize: 50, lineHeight: 1, letterSpacing: 0.5, padding: "15px 22px 16px", boxShadow: "0 6px 22px rgba(0,0,0,0.5)" }}>{stamp}</div>
      ) : null}
    </AbsoluteFill>
  );
};

const Y = "#FFC62B";
const top = "linear-gradient(180deg, rgba(2,8,15,0.55) 0%, rgba(2,8,15,0) 46%)";
const left = "linear-gradient(90deg, rgba(2,8,15,0.74) 0%, rgba(2,8,15,0.45) 30%, rgba(2,8,15,0) 52%)";
export const THUMBS06: { id: string; props: Thumb06Props }[] = [
  { id: "Thumb06-A-KeepIt", props: { plate: "A", shade: top, lines: [{ text: "KEEP IT?", x: 430, y: 114, size: 334 }] } },
  { id: "Thumb06-B-4Warnings", props: { plate: "B", shade: left, lines: [{ text: "4", x: 46, y: 118, size: 640, color: Y }, { text: "WARNINGS", x: 46, y: 778, size: 232 }] } },
  { id: "Thumb06-F-6CameUpAlive", props: { plate: "B", shade: left, lines: [{ text: "6", x: 46, y: 116, size: 470, color: Y }, { text: "CAME UP", x: 46, y: 590, size: 222 }, { text: "ALIVE", x: 46, y: 806, size: 222 }] } },
  { id: "Thumb06-G-RefusedHelp", props: { plate: "G", shade: "radial-gradient(ellipse 58% 72% at 12% 30%, rgba(2,8,15,0.62) 0%, rgba(2,8,15,0) 100%)", lines: [{ text: "6 IN THE ICE", x: 42, y: 126, size: 158 }, { text: "1 REFUSED", x: 40, y: 282, size: 236, color: Y }, { text: "HELP", x: 40, y: 506, size: 236, color: Y }] } },
  { id: "Thumb06-G2-RefusedHelp-Short", props: { plate: "G", shade: "radial-gradient(ellipse 58% 72% at 12% 30%, rgba(2,8,15,0.62) 0%, rgba(2,8,15,0) 100%)", lines: [{ text: "1 REFUSED", x: 40, y: 196, size: 236, color: "#FBFCFD" }, { text: "HELP", x: 40, y: 420, size: 270, color: Y }] } },
  { id: "Thumb06-H-InTheWreck", props: { plate: "H", shade: "radial-gradient(ellipse 50% 66% at 12% 28%, rgba(2,8,15,0.66) 0%, rgba(2,8,15,0) 100%)", lines: [{ text: "6 IN THE ICE", x: 42, y: 122, size: 158 }, { text: "1 REFUSED", x: 40, y: 268, size: 200, color: Y }, { text: "HELP", x: 40, y: 456, size: 200, color: Y }] } },
  { id: "Thumb06-C-CantHoldOn", props: { plate: "C", shade: "radial-gradient(ellipse 52% 50% at 16% 22%, rgba(2,8,15,0.8) 0%, rgba(2,8,15,0) 100%)", lines: [{ text: "CAN'T", x: 44, y: 134, size: 204 }, { text: "HOLD ON", x: 44, y: 322, size: 204 }] } },
  { id: "Thumb06-E-KeepIt-Ring", props: { plate: "E", shade: left, lines: [{ text: "KEEP", x: 44, y: 130, size: 262 }, { text: "IT?", x: 44, y: 368, size: 262, color: Y }] } },
  { id: "Thumb06-A-NoText", props: { plate: "A", lines: [] } },
  { id: "Thumb06-C-NoText", props: { plate: "C", lines: [] } },
];
