import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { DATA_FONT } from "../brand/theme";

// Episode 07 thumbnails, 1920 x 1080. Plates: episodes/07-mcnish-endurance/visuals/thumbs/make_plates.py
// (A, B: our own AI frames, illustrations; C: a real photograph by Frank Hurley, 1915, toned, sky added above).
const { fontFamily: ANTON } = loadAnton("normal", { weights: ["400"], subsets: ["latin"] });
type Line = { text: string; x: number; y: number; size: number; color?: string };
export type Thumb07Props = { plate: "A" | "B" | "C"; lines: Line[]; stamp?: string | null; shade?: string };

export const Thumb07: React.FC<Thumb07Props> = ({ plate, lines, stamp = "TRUE STORY · ENDURANCE", shade }) => (
  <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    <Img src={staticFile(`episodes/07/thumbs/plate_${plate}.jpg`)} style={{ width: 1920, height: 1080 }} />
    {shade ? <AbsoluteFill style={{ background: shade }} /> : null}
    {lines.map((l) => (
      <div key={l.text} style={{ position: "absolute", left: l.x, top: l.y, fontFamily: ANTON, fontSize: l.size, lineHeight: 1, letterSpacing: -l.size * 0.008, whiteSpace: "nowrap", color: l.color ?? "#FBFCFD", filter: "drop-shadow(0 6px 5px rgba(0,0,0,0.55)) drop-shadow(0 0 34px rgba(0,6,14,0.75))" }}>{l.text}</div>
    ))}
    {stamp ? <div style={{ position: "absolute", left: 40, top: 36, background: "#D3131B", color: "#fff", fontFamily: DATA_FONT, fontWeight: 900, fontSize: 50, lineHeight: 1, letterSpacing: 0.5, padding: "15px 22px 16px", boxShadow: "0 6px 22px rgba(0,0,0,0.5)" }}>{stamp}</div> : null}
  </AbsoluteFill>
);

const Y = "#FFC62B";
const top = "linear-gradient(180deg, rgba(2,8,15,0.5) 0%, rgba(2,8,15,0) 50%)";
export const THUMBS07: { id: string; props: Thumb07Props }[] = [
  { id: "Thumb07-A-Mutiny", props: { plate: "A", shade: top, lines: [{ text: "MUTINY?", x: 38, y: 130, size: 250, color: Y }] } },
  { id: "Thumb07-A-NoText", props: { plate: "A", lines: [], stamp: null } },
  { id: "Thumb07-B-WhoWasRight", props: { plate: "B", lines: [{ text: "WHO WAS", x: 950, y: 48, size: 146 }, { text: "RIGHT?", x: 1494, y: 48, size: 146, color: Y }] } },
  { id: "Thumb07-C-NoRescue", props: { plate: "C", lines: [{ text: "28 MEN.", x: 42, y: 130, size: 176 }, { text: "NO RESCUE.", x: 42, y: 308, size: 176, color: Y }] } },
];
