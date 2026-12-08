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
// v3b (creator 8 Dec): the white aircraft vanished into the grey storm on a phone. Now a dark silhouette with a bright
// rim and a white halo (dark-on-light-glow reads at 168 px wide), still no real livery.
const Electra: React.FC<{ x: number; y: number; w: number; rot: number; dark?: boolean }> = ({ x, y, w, rot, dark }) => (
  <svg viewBox="0 0 600 160" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible", filter: dark ? "drop-shadow(0 0 3px #FFFFFF) drop-shadow(0 0 14px rgba(255,255,255,0.85)) drop-shadow(0 0 30px rgba(220,235,255,0.6))" : "drop-shadow(0 6px 10px rgba(0,30,60,0.35))" }}>
    <g fill={dark ? "#141C24" : "#EEF2F6"} stroke={dark ? "#F4F8FC" : "#5B6B7C"} strokeWidth={dark ? 5 : 3}>
      {/* front part */}
      <path d="M20 80 Q30 58 80 56 L300 56 L300 104 L80 104 Q30 102 20 80 Z" />
      <path d="M150 74 L330 66 L380 70 L170 90 Z" fill={dark ? "#2A3642" : "#DCE3EA"} />
      <rect x={210} y={58} width={16} height={22} rx={6} fill={dark ? "#2A3642" : "#C9D2DB"} />
      <rect x={260} y={58} width={16} height={22} rx={6} fill={dark ? "#2A3642" : "#C9D2DB"} />
      {[100, 125, 150, 175, 200, 225, 250, 275].map((cx) => <circle key={cx} cx={cx} cy={72} r={dark ? 5 : 4} fill={dark ? "#FFD27A" : "#5B6B7C"} stroke="none" />)}
    </g>
    {/* the break: the tail section torn away, tumbling */}
    <g transform="translate(345 92) rotate(28)" fill={dark ? "#141C24" : "#EEF2F6"} stroke={dark ? "#F4F8FC" : "#5B6B7C"} strokeWidth={dark ? 5 : 3}>
      <path d="M0 -24 L170 -22 L230 -70 L250 -70 L232 -18 L250 -6 L232 4 L170 22 L0 24 Z" />
    </g>
    {[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={312 + i * 11} y={70 + (i % 2) * 26} width={9} height={6} fill={dark ? "#F4F8FC" : "#8796A6"} transform={`rotate(${i * 37} ${316 + i * 11} ${73 + (i % 2) * 26})`} />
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

// v3 (creator 8 Dec): "make the forest below dense and more dangerous". The ground is now the episode's own storm
// shot (AI_CLIP_CANOPY_FALL at 6.6 s, a place, no person): storm cloud over an unbroken dark canopy and a flooded river.
const SeatThumb: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#0B1A10", overflow: "hidden" }}>
    <Img src={staticFile(`${S}T04_storm-canopy_CANOPY_FALL-6.6s.jpg`)} style={{ position: "absolute", left: -40, top: -10, width: 1360, height: 765, objectFit: "cover", filter: "contrast(1.25) saturate(1.3) brightness(1.08)" }} />
    {/* the storm sky lifted so the aircraft reads; the canopy kept deep */}
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(200,215,230,0.28) 0%, rgba(200,215,230,0.08) 22%, rgba(0,0,0,0) 30%, rgba(0,10,4,0.25) 100%)" }} />
    {/* a lightning bolt in the cloud behind the aircraft */}
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
      <path d="M1210 0 L1170 70 L1192 74 L1140 160 L1162 162 L1120 240" fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinejoin="round" style={{ filter: "drop-shadow(0 0 10px #CFE3FF) drop-shadow(0 0 22px #9CC2FF)" }} />
    </svg>
    <Electra x={665} y={24} w={480} rot={-6} dark />
    <SeatRow x={830} y={290} w={190} rot={-24} />
    {[0, 1, 2].map((i) => (
      <div key={i} style={{ position: "absolute", left: 905 + i * 34, top: 200 + i * 8, width: 5, height: 90, borderRadius: 4, background: "linear-gradient(180deg, rgba(255,255,255,0), rgba(255,255,255,0.9))", rotate: "-24deg" }} />
    ))}
    {/* the one focal point */}
    <div style={{ position: "absolute", left: 790, top: 260, width: 280, height: 230, borderRadius: "50%", border: `9px solid ${RED}`, boxShadow: "0 0 0 3px rgba(0,0,0,0.35), 0 0 30px rgba(232,53,43,0.5)" }} />
    <Words lines={p.lines} accent={p.accent} size={165} left={46} top={190} color={YELLOW} />
  </AbsoluteFill>
);

// the Pachitea's channel on the Puerto Inca sheet as placed below (traced by script, 10 px steps)
const RIVER_PATH =
  "M450 536 L444 527 L437 520 L428 515 L420 510 L411 505 L402 500 L395 494 L388 486 L384 477 L383 467 L384 457 L388 448 L394 440 L401 434 L410 428 L419 424 L428 420 L438 418 L448 417 L458 416 L468 415 L477 412 L484 405 L484 395 L483 385 L488 376 L496 371 L504 365 L510 357 L514 348 L516 338 L518 328 L522 319 L529 312 L538 308 L548 306 L558 305 L568 304 L577 299 L584 292 L589 284 L593 275 L597 266 L601 256 L604 247 L606 237 L606 227 L605 217 L605 207 L605 197 L605 187 L604 177 L604 167 L605 157 L603 147 L600 138 L596 128 L592 119 L589 110 L586 100 L581 91 L577 82 L576 72 L577 62 L584 55 L594 53 L604 53 L614 52 L624 51 L634 50 L643 51 L653 53 L662 57 L669 65 L672 74 L674 84 L679 93 L685 101 L691 108 L699 115 L708 119 L717 119 L725 113 L728 103 L727 93 L726 83 L725 74 L724 64 L723 54 L721 44 L719 38";

const MapThumb: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#DDEBD5", overflow: "hidden" }}>
    {/* US Army Map Service 1952, Puerto Inca sheet (public domain): the Pachitea meanders down the left */}
    <Img src={staticFile(`${S}M03_Puerto-Inca-1952-100k_3840.jpg`)} style={{ position: "absolute", left: -260, top: -120, width: 2200, height: "auto", filter: "saturate(1.5) contrast(1.15) brightness(1.02)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(10,30,20,0.0) 0%, rgba(10,30,20,0.0) 55%, rgba(10,30,20,0.0) 100%)" }} />
    {/* v3 (creator 8 Dec): the red path now runs ON the river -- traced from the sheet's own blue (river) pixels, a
        cost-weighted shortest path kept to the channel's centre, downstream (north) to the top edge. Illustrative, not
        her surveyed route. */}
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
      <path d={RIVER_PATH} fill="none" stroke="rgba(0,0,0,0.35)" strokeWidth={17} strokeDasharray="2 22" strokeLinecap="round" strokeLinejoin="round" />
      <path d={RIVER_PATH} fill="none" stroke={RED} strokeWidth={12} strokeDasharray="2 22" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx={450} cy={536} r={15} fill={RED} stroke="#FFFFFF" strokeWidth={4} />
      <path d="M712 0 L694 38 L734 34 Z" fill={RED} stroke="#FFFFFF" strokeWidth={4} strokeLinejoin="round" />
    </svg>
    <Words lines={p.lines} accent={p.accent} size={108} left={612} top={505} color={YELLOW} />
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
