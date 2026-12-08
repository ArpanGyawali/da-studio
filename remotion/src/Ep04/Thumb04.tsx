import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { z } from "zod";
import { DATA_FONT } from "../brand/theme";

// Episode 04 thumbnails, v2 (8 Dec), built to the playbook's thumbnail rules (29 Nov, after ep03's 1.2% CTR):
// real or clearly illustrative image, 0-4 words with the number, daylight and high contrast, one focal point, one red
// accent, title and thumbnail never repeat each other. Three genuinely different versions for Test & Compare:
//   A "1 OF 92"          illustration: the Electra breaking apart high over a bright canopy, one seat row circled.
//   B "FOLLOW THE WATER" geography: the 1952 US Army topo sheet (public domain), a dotted line down to the Pachitea.
//   C "ALONE AT 17"      the real person: Juliane Koepcke in 2019 (Cancilleria del Peru, CC BY-SA 2.0), the forest.
// No photo of her at 17, no wreck photo, no AI person, no body.

export const thumb04Schema = z.object({
  variant: z.enum(["seat", "map", "face"]),
  lines: z.array(z.string()),
  accent: z.string(),
});
export type Thumb04Props = z.infer<typeof thumb04Schema>;

const WHITE = "#F7FAFC";
const RED = "#E8352B";
const YELLOW = "#FFC531";
const S = "episodes/04/stills/";

const Words: React.FC<{ lines: string[]; accent: string; size: number; left?: number; top?: number; color?: string; dark?: boolean }> = (p) => (
  <div style={{ position: "absolute", left: p.left ?? 60, top: p.top ?? 60 }}>
    {p.lines.map((l, i) => (
      <div
        key={i}
        style={{
          fontFamily: DATA_FONT,
          fontWeight: 900,
          fontSize: p.size,
          lineHeight: 0.9,
          letterSpacing: -4,
          wordSpacing: "0.12em",
          color: l === p.accent ? (p.color ?? YELLOW) : WHITE,
          WebkitTextStroke: p.dark ? "0px" : "3px rgba(0,0,0,0.85)",
          paintOrder: "stroke fill",
          textShadow: "0 8px 0 rgba(0,0,0,0.35), 0 4px 24px rgba(0,0,0,0.6)",
          whiteSpace: "nowrap",
        }}
      >
        {l}
      </div>
    ))}
  </div>
);

// A four-engine turboprop, side view, drawn (not a photo, not the real aircraft's livery); broken behind the wing.
const Electra: React.FC<{ x: number; y: number; w: number; rot: number }> = ({ x, y, w, rot }) => (
  <svg viewBox="0 0 600 160" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible", filter: "drop-shadow(0 6px 10px rgba(0,30,60,0.35))" }}>
    <g fill="#EEF2F6" stroke="#5B6B7C" strokeWidth={3}>
      {/* front part */}
      <path d="M20 80 Q30 58 80 56 L300 56 L300 104 L80 104 Q30 102 20 80 Z" />
      <path d="M150 74 L330 66 L380 70 L170 90 Z" fill="#DCE3EA" />
      <rect x={210} y={58} width={16} height={22} rx={6} fill="#C9D2DB" />
      <rect x={260} y={58} width={16} height={22} rx={6} fill="#C9D2DB" />
      {[100, 125, 150, 175, 200, 225, 250, 275].map((cx) => <circle key={cx} cx={cx} cy={72} r={4} fill="#5B6B7C" stroke="none" />)}
    </g>
    {/* the break: the tail section torn away, tumbling */}
    <g transform="translate(345 92) rotate(28)" fill="#EEF2F6" stroke="#5B6B7C" strokeWidth={3}>
      <path d="M0 -24 L170 -22 L230 -70 L250 -70 L232 -18 L250 -6 L232 4 L170 22 L0 24 Z" />
    </g>
    {[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={312 + i * 11} y={70 + (i % 2) * 26} width={9} height={6} fill="#8796A6" transform={`rotate(${i * 37} ${316 + i * 11} ${73 + (i % 2) * 26})`} />
    ))}
  </svg>
);

// One row of three seats, side-on and turned, falling.
const SeatRow: React.FC<{ x: number; y: number; w: number; rot: number }> = ({ x, y, w, rot }) => (
  <svg viewBox="0 0 240 200" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible", filter: "drop-shadow(0 8px 10px rgba(0,0,0,0.35))" }}>
    {[0, 1, 2].map((i) => (
      <g key={i} transform={`translate(${i * 62} ${i * -6})`}>
        <rect x={10} y={20} width={44} height={110} rx={10} fill="#2F5D8A" stroke="#13263A" strokeWidth={4} />
        <rect x={6} y={118} width={60} height={30} rx={8} fill="#3B6EA0" stroke="#13263A" strokeWidth={4} />
        <rect x={14} y={26} width={36} height={16} rx={5} fill="#D9E4EE" />
      </g>
    ))}
    <rect x={0} y={150} width={196} height={10} rx={4} fill="#8A98A6" stroke="#13263A" strokeWidth={3} />
    <rect x={20} y={158} width={8} height={30} fill="#8A98A6" />
    <rect x={160} y={146} width={8} height={30} fill="#8A98A6" />
  </svg>
);

const SeatThumb: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ background: "linear-gradient(180deg, #2E7FD0 0%, #6FB3EA 45%, #CFE8F7 72%)", overflow: "hidden" }}>
    {/* real canopy (Panguana 2004, CC BY-SA) as the ground, bright and green */}
    <Img src={staticFile(`${S}M06g_Panguana-Lupuna-2004-1.jpg`)} style={{ position: "absolute", left: 0, top: 330, width: 1280, height: 560, objectFit: "cover", objectPosition: "50% 78%", filter: "saturate(1.35) brightness(1.05) contrast(1.1)", WebkitMaskImage: "linear-gradient(180deg, transparent 0%, #000 22%)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(207,232,247,0) 44%, rgba(220,238,250,0.5) 52%, rgba(207,232,247,0) 62%)" }} />
    <Electra x={720} y={40} w={430} rot={-6} />
    <SeatRow x={830} y={300} w={190} rot={-24} />
    {/* fall streaks above the seats */}
    {[0, 1, 2].map((i) => (
      <div key={i} style={{ position: "absolute", left: 905 + i * 34, top: 210 + i * 8, width: 5, height: 90, borderRadius: 4, background: "linear-gradient(180deg, rgba(255,255,255,0), rgba(255,255,255,0.9))", rotate: "-24deg" }} />
    ))}
    {/* the one focal point */}
    <div style={{ position: "absolute", left: 790, top: 270, width: 280, height: 230, borderRadius: "50%", border: `9px solid ${RED}`, boxShadow: "0 0 0 3px rgba(0,0,0,0.25)" }} />
    <Words lines={p.lines} accent={p.accent} size={210} left={56} top={150} color={YELLOW} />
  </AbsoluteFill>
);

const MapThumb: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#DDEBD5", overflow: "hidden" }}>
    {/* US Army Map Service 1952, Puerto Inca sheet (public domain): the Pachitea meanders down the left */}
    <Img src={staticFile(`${S}M03_Puerto-Inca-1952-100k_3840.jpg`)} style={{ position: "absolute", left: -260, top: -120, width: 2200, height: "auto", filter: "saturate(1.5) contrast(1.15) brightness(1.02)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(10,30,20,0.0) 0%, rgba(10,30,20,0.0) 55%, rgba(10,30,20,0.0) 100%)" }} />
    {/* an illustrative path (not a surveyed route): from the hills, down a stream, to the big river */}
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
      <path d="M1140 330 C1080 360 1040 420 960 430 S800 450 720 470 S600 470 548 455" fill="none" stroke={RED} strokeWidth={11} strokeDasharray="4 22" strokeLinecap="round" />
      <path d="M1122 312 L1158 348 M1158 312 L1122 348" stroke={RED} strokeWidth={11} strokeLinecap="round" />
    </svg>
    {/* yellow arrow onto the river (the Pachitea bend) */}
    <svg width={220} height={140} style={{ position: "absolute", left: 325, top: 432, rotate: "-30deg" }} viewBox="0 0 220 140">
      <path d="M10 30 L150 70 L140 40 L210 90 L120 120 L135 92 L5 60 Z" fill={YELLOW} stroke="#1A1A1A" strokeWidth={5} strokeLinejoin="round" />
    </svg>
    <Words lines={p.lines} accent={p.accent} size={150} left={50} top={50} color={YELLOW} />
  </AbsoluteFill>
);

const FaceThumb: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#0E2A14", overflow: "hidden" }}>
    {/* bright forest on the right (Panguana 2004, CC BY-SA) */}
    <Img src={staticFile(`${S}M06g_Panguana-Lupuna-2004-1.jpg`)} style={{ position: "absolute", left: 360, top: 0, width: 920, height: 720, objectFit: "cover", objectPosition: "50% 40%", filter: "saturate(1.3) contrast(1.08)" }} />
    {/* Juliane Koepcke, 2019, at the ceremony in Lima (real photo, respectful) on the left */}
    <div style={{ position: "absolute", left: 0, top: 0, width: 560, height: 720, overflow: "hidden", WebkitMaskImage: "linear-gradient(90deg, #000 78%, transparent 100%)" }}>
      <Img src={staticFile(`${S}M12b_Koepcke_2019_46616983225_cropped.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 22%", filter: "contrast(1.05) brightness(1.05)" }} />
    </div>
    <Words lines={p.lines} accent={p.accent} size={170} left={520} top={360} color={YELLOW} />
  </AbsoluteFill>
);

export const Thumb04: React.FC<Thumb04Props> = (p) =>
  p.variant === "seat" ? <SeatThumb {...p} /> : p.variant === "map" ? <MapThumb {...p} /> : <FaceThumb {...p} />;
