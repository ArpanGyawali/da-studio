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
  forest: z.enum(["creek", "up", "lupuna"]).optional(),
  // v5 (9 Dec, launch-day CTR 1.8%): lift the dark forest so the frame does not sink into YouTube's dark feed
  bright: z.boolean().optional(),
  // v6 (9 Dec, creator): A as a film frame -- "1 ALIVE" sits just above the horizon, "OF 92" just below it, plus a
  // teal/orange grade, a warm glow along the horizon, vignette and film grain
  cinema: z.boolean().optional(),
});
export type Thumb04Props = z.infer<typeof thumb04Schema>;

const WHITE = "#F7FAFC";
const RED = "#E8352B";
const YELLOW = "#FFC531";
const S = "episodes/04/stills/";

const Words: React.FC<{ lines: string[]; accent: string; size: number; left?: number; top?: number; color?: string; dark?: boolean; firstSize?: number }> = (p) => (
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
        {p.firstSize && i === 0 && l.includes(" ") ? (
          // the number set larger than the rest of the line, on the same baseline
          <>
            <span style={{ fontSize: p.firstSize }}>{l.split(" ")[0]}</span> {l.split(" ").slice(1).join(" ")}
          </>
        ) : (
          l
        )}
      </div>
    ))}
  </div>
);

// A four-engine turboprop, side view, drawn (not a photo, not the real aircraft's livery); broken behind the wing.
// v3b (creator 8 Dec): the white aircraft vanished into the grey storm on a phone. Now a dark silhouette with a bright
// rim and a white halo (dark-on-light-glow reads at 168 px wide), still no real livery.
// v4 (creator 8 Dec, "make the airplane look even better"): a truer Electra profile -- rounded nose and cockpit glass,
// long tube, four nacelles with spinning prop discs on a low wing seen slightly from above, tall fin with dorsal
// fillet; a jagged tear with fire, a smoke trail and debris. Still a dark silhouette with the white halo for phones.
const ElectraV4: React.FC<{ x: number; y: number; w: number; rot: number }> = ({ x, y, w, rot }) => {
  const BODY = "#121A22", EDGE = "#F4F8FC", PART = "#26323E";
  return (
    <svg viewBox="0 0 680 230" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible" }}>
      <defs>
        <radialGradient id="e4fire" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#FFF4C2" />
          <stop offset="35%" stopColor="#FFB02E" />
          <stop offset="75%" stopColor="#E8352B" stopOpacity="0.85" />
          <stop offset="100%" stopColor="#E8352B" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="e4body" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#3A4856" />
          <stop offset="45%" stopColor={BODY} />
          <stop offset="100%" stopColor="#070B10" />
        </linearGradient>
        <filter id="e4halo" x="-20%" y="-40%" width="140%" height="180%">
          <feDropShadow dx="0" dy="0" stdDeviation="2" floodColor="#FFFFFF" />
          <feDropShadow dx="0" dy="0" stdDeviation="9" floodColor="#FFFFFF" floodOpacity="0.8" />
          <feDropShadow dx="0" dy="0" stdDeviation="22" floodColor="#DCEBFF" floodOpacity="0.55" />
        </filter>
        <filter id="e4blur"><feGaussianBlur stdDeviation="6" /></filter>
      </defs>
      {/* smoke trail streaming back from the tear (the aircraft travels left) */}
      <g filter="url(#e4blur)" opacity={0.9}>
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
          <circle key={i} cx={360 + i * 40} cy={78 - i * 16} r={18 + i * 8} fill={i < 3 ? "#1C1C1C" : "#3A3D40"} opacity={1 - i * 0.1} />
        ))}
      </g>
      {/* flame tongues trailing from the tear */}
      {[[350, 86, 120, -24], [356, 100, 96, -14], [348, 112, 70, -4]].map(([cx, cy, len, ang], i) => (
        <path key={i} d={`M${cx} ${cy - 10} Q${cx + len * 0.5} ${cy - 16} ${cx + len} ${cy} Q${cx + len * 0.5} ${cy + 14} ${cx} ${cy + 10} Z`} fill={i === 1 ? "#FFD27A" : "#FF8A1F"} opacity={0.9} transform={`rotate(${ang} ${cx} ${cy})`} />
      ))}
      <g filter="url(#e4halo)">
        {/* far wing + far engines (behind the fuselage) */}
        <path d="M196 78 L262 78 L300 30 L284 26 Z" fill={PART} stroke={EDGE} strokeWidth={4} strokeLinejoin="round" />
        <rect x={226} y={54} width={30} height={12} rx={6} fill={PART} stroke={EDGE} strokeWidth={3} transform="rotate(-8 241 60)" />
        <rect x={252} y={36} width={28} height={11} rx={5} fill={PART} stroke={EDGE} strokeWidth={3} transform="rotate(-8 266 41)" />
        {/* front section: nose to the tear */}
        <path
          d="M12 100 C14 84 34 74 70 72 L338 70 L328 82 L342 92 L326 102 L338 114 L326 124 L70 126 C34 124 12 114 12 100 Z"
          fill="url(#e4body)" stroke={EDGE} strokeWidth={5} strokeLinejoin="round"
        />
        {/* cockpit glass */}
        <path d="M30 88 L44 80 L62 79 L60 89 Z" fill="#9FC3E0" stroke={EDGE} strokeWidth={2} />
        {/* cabin windows, lit */}
        {Array.from({ length: 13 }, (_, i) => 92 + i * 18).map((cx) => <rect key={cx} x={cx} y={84} width={8} height={10} rx={3} fill="#FFD27A" />)}
        {/* near wing, swept down toward the viewer, with two nacelles and prop discs */}
        <path d="M180 112 L268 112 L330 182 L300 190 Z" fill={PART} stroke={EDGE} strokeWidth={4} strokeLinejoin="round" />
        {[[226, 132], [270, 160]].map(([cx, cy], i) => (
          <g key={i}>
            <rect x={cx - 26} y={cy - 9} width={48} height={18} rx={9} fill={BODY} stroke={EDGE} strokeWidth={3} />
            <ellipse cx={cx - 30} cy={cy} rx={6} ry={30} fill="rgba(235,242,250,0.55)" stroke="#FFFFFF" strokeWidth={2.5} />
            <rect x={cx - 33} y={cy - 3} width={6} height={6} rx={2} fill="#F4F8FC" />
          </g>
        ))}
        {/* tail section, torn off and tumbling */}
        <g transform="translate(440 150) rotate(38)">
          <path d="M0 -26 L150 -18 L214 -6 L214 6 L150 16 L0 26 L10 14 L-4 4 L10 -6 L-2 -16 Z" fill="url(#e4body)" stroke={EDGE} strokeWidth={5} strokeLinejoin="round" />
          <path d="M120 -18 L176 -84 L206 -86 L204 -6 Z" fill={BODY} stroke={EDGE} strokeWidth={5} strokeLinejoin="round" />
          <path d="M168 2 L232 -18 L240 -8 L178 12 Z" fill={PART} stroke={EDGE} strokeWidth={3} strokeLinejoin="round" />
          {[24, 42, 60, 78].map((cx) => <rect key={cx} x={cx} y={-12} width={7} height={9} rx={3} fill="#FFD27A" opacity={0.8} />)}
        </g>
      </g>
      {/* fire in the tear */}
      <ellipse cx={352} cy={100} rx={46} ry={34} fill="url(#e4fire)" />
      <ellipse cx={346} cy={98} rx={18} ry={14} fill="#FFF4C2" opacity={0.9} />
      {/* debris */}
      {[[384, 150, 14, 20], [410, 60, 10, 35], [338, 158, 9, 70], [430, 128, 12, 110], [460, 172, 8, 15], [398, 34, 7, 60]].map(([cx, cy, s, r], i) => (
        <rect key={i} x={cx} y={cy} width={s} height={s * 0.6} fill={i % 2 ? "#F4F8FC" : "#121A22"} stroke="#F4F8FC" strokeWidth={1.5} transform={`rotate(${r} ${cx} ${cy})`} />
      ))}
    </svg>
  );
};

// v5 (creator 9 Dec, "make the plane and the seats more realistic"): a painted, shaded Electra instead of the flat
// silhouette -- polished-metal fuselage with cylindrical light, a generic dark-blue cheatline (no real livery), lit and
// dark windows, shaded wings and long nacelles, blurred prop discs, the torn section open on its frames, layered fire,
// billowing smoke. Still clearly an illustration, never a fake photo of the event (playbook rule 1).
const ElectraV5: React.FC<{ x: number; y: number; w: number; rot: number }> = ({ x, y, w, rot }) => {
  const FUS = "M12 100 C14 84 34 74 70 72 L338 70 L328 82 L342 92 L326 102 L338 114 L326 124 L70 126 C34 124 12 114 12 100 Z";
  const TAIL = "M0 -26 L150 -18 L214 -6 L214 6 L150 16 L0 26 L10 14 L-4 4 L10 -6 L-2 -16 Z";
  const lit = [0, 1, 3, 4, 6, 8, 9, 11, 12];
  return (
    <svg viewBox="0 0 680 230" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible" }}>
      <defs>
        <linearGradient id="e5metal" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#FBFCFD" />
          <stop offset="22%" stopColor="#E3E8ED" />
          <stop offset="50%" stopColor="#B3BCC6" />
          <stop offset="78%" stopColor="#6F7A86" />
          <stop offset="100%" stopColor="#3A434D" />
        </linearGradient>
        <linearGradient id="e5wing" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#E6EBF0" />
          <stop offset="55%" stopColor="#A2ACB7" />
          <stop offset="100%" stopColor="#5E6873" />
        </linearGradient>
        <linearGradient id="e5wingFar" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#9AA5B0" />
          <stop offset="100%" stopColor="#56606B" />
        </linearGradient>
        <linearGradient id="e5nac" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#F2F5F8" />
          <stop offset="50%" stopColor="#9BA6B1" />
          <stop offset="100%" stopColor="#47515B" />
        </linearGradient>
        <radialGradient id="e5prop" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#EEF3F8" stopOpacity="0.85" />
          <stop offset="70%" stopColor="#D5DFE8" stopOpacity="0.55" />
          <stop offset="100%" stopColor="#C7D2DC" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="e5fire" cx="45%" cy="50%" r="55%">
          <stop offset="0%" stopColor="#FFFBE0" />
          <stop offset="25%" stopColor="#FFD067" />
          <stop offset="55%" stopColor="#FF7A1A" stopOpacity="0.9" />
          <stop offset="100%" stopColor="#C92A10" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="e5flame" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#FFF3B0" />
          <stop offset="40%" stopColor="#FF9A2A" />
          <stop offset="100%" stopColor="#D8361A" stopOpacity="0" />
        </linearGradient>
        <clipPath id="e5fusClip"><path d={FUS} /></clipPath>
        <clipPath id="e5tailClip"><path d={TAIL} /></clipPath>
        <filter id="e5smoke" x="-50%" y="-50%" width="200%" height="200%">
          <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves={3} seed={4} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale={38} xChannelSelector="R" yChannelSelector="G" result="d" />
          <feGaussianBlur in="d" stdDeviation="5" />
        </filter>
        <filter id="e5soft"><feGaussianBlur stdDeviation="2.2" /></filter>
        <filter id="e5glow" x="-30%" y="-60%" width="160%" height="220%">
          <feDropShadow dx="0" dy="0" stdDeviation="10" floodColor="#FFFFFF" floodOpacity="0.35" />
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#000000" floodOpacity="0.35" />
        </filter>
      </defs>

      {/* billowing smoke streaming back from the tear (the aircraft travels left) */}
      <g filter="url(#e5smoke)">
        {[0, 1, 2, 3, 4, 5, 6, 7, 8].map((i) => (
          <circle key={i} cx={350 + i * 38} cy={84 - i * 15} r={16 + i * 9} fill={i < 3 ? "#16181A" : i < 6 ? "#2C3034" : "#4A4F55"} opacity={0.95 - i * 0.08} />
        ))}
      </g>

      <g filter="url(#e5glow)">
        {/* far wing and far nacelles, behind the fuselage, in shade */}
        <path d="M196 78 L262 78 L300 30 L284 26 Z" fill="url(#e5wingFar)" />
        {[[241, 60], [266, 41]].map(([cx, cy], i) => (
          <g key={i} transform={`rotate(-8 ${cx} ${cy})`}>
            <rect x={cx - 20} y={cy - 6} width={40} height={12} rx={6} fill="#6E7984" />
            <ellipse cx={cx - 23} cy={cy} rx={4} ry={18} fill="url(#e5prop)" />
          </g>
        ))}

        {/* fuselage: polished metal lit from above, generic cheatline, windows */}
        <path d={FUS} fill="url(#e5metal)" />
        <g clipPath="url(#e5fusClip)">
          <rect x={0} y={93} width={360} height={6} fill="#1F3D66" />
          <rect x={0} y={99.5} width={360} height={1.6} fill="#C9D6E4" opacity={0.8} />
          {/* panel lines */}
          {[70, 120, 175, 230, 285].map((px) => <line key={px} x1={px} y1={70} x2={px} y2={126} stroke="#5E6873" strokeWidth={0.8} opacity={0.45} />)}
          {/* specular streak */}
          <rect x={0} y={75} width={360} height={3} fill="#FFFFFF" opacity={0.7} filter="url(#e5soft)" />
          {/* the torn end: open on its frames, lit by the fire */}
          {/* scorched skin before the tear, then the dark open end with one bent frame catching the firelight */}
          <path d="M282 70 L338 70 L328 82 L342 92 L326 102 L338 114 L326 124 L282 126 Z" fill="#2A2420" opacity={0.55} filter="url(#e5soft)" />
          <path d="M318 70 L338 70 L328 82 L342 92 L326 102 L338 114 L326 124 L316 126 L322 112 L314 98 L321 84 Z" fill="#120C08" />
          <path d="M320 73 C316 88 324 100 317 122" stroke="#FFB24A" strokeWidth={2} fill="none" opacity={0.85} />
        </g>
        {/* cockpit glass */}
        <path d="M28 89 L42 80.5 L62 79 L60 89.5 Z" fill="#1C2A38" />
        <path d="M33 86 L43 81.5 L52 81 L46 85 Z" fill="#BFD7EA" opacity={0.85} />
        {/* cabin windows: some lit, some dark */}
        {Array.from({ length: 13 }, (_, i) => i).map((i) => (
          <rect key={i} x={92 + i * 16} y={83} width={6.5} height={8} rx={3} fill={lit.includes(i) ? "#FFD27A" : "#26323E"} />
        ))}

        {/* near wing with two long nacelles and blurred props */}
        <path d="M180 112 L268 112 L330 182 L300 190 Z" fill="url(#e5wing)" />
        <path d="M180 112 L268 112" stroke="#FFFFFF" strokeWidth={1.4} opacity={0.8} />
        {[[226, 132], [270, 160]].map(([cx, cy], i) => (
          <g key={i}>
            <path d={`M${cx - 30} ${cy} C${cx - 30} ${cy - 10} ${cx - 18} ${cy - 11} ${cx} ${cy - 10} L${cx + 34} ${cy - 6} L${cx + 34} ${cy + 6} L${cx} ${cy + 10} C${cx - 18} ${cy + 11} ${cx - 30} ${cy + 10} ${cx - 30} ${cy} Z`} fill="url(#e5nac)" />
            <path d={`M${cx - 30} ${cy} L${cx - 38} ${cy - 3} L${cx - 38} ${cy + 3} Z`} fill="#2B333B" />
            <ellipse cx={cx - 37} cy={cy} rx={7} ry={33} fill="url(#e5prop)" />
            <ellipse cx={cx - 37} cy={cy} rx={7} ry={33} fill="none" stroke="#FFFFFF" strokeWidth={1.4} opacity={0.6} />
            <path d={`M${cx - 38} ${cy - 30} L${cx - 36} ${cy + 30}`} stroke="#FFFFFF" strokeWidth={1.2} opacity={0.35} />
          </g>
        ))}

        {/* tail section, torn off and tumbling */}
        <g transform="translate(440 150) rotate(38)">
          <path d="M120 -18 L176 -84 L206 -86 L204 -6 Z" fill="url(#e5wing)" />
          <path d={TAIL} fill="url(#e5metal)" />
          <g clipPath="url(#e5tailClip)">
            <rect x={-10} y={-3} width={240} height={5} fill="#1F3D66" />
            <path d="M-6 -26 L14 -26 L4 -14 L16 -4 L4 6 L16 16 L2 26 L-6 26 Z" fill="#1A120C" />
            {[6, 12].map((fx) => <line key={fx} x1={fx} y1={-24} x2={fx} y2={24} stroke="#FF9A3A" strokeWidth={1.6} opacity={0.6} />)}
          </g>
          <path d="M168 2 L232 -18 L240 -8 L178 12 Z" fill="url(#e5wingFar)" />
          {[24, 40, 56, 72].map((cx, i) => <rect key={cx} x={cx} y={-12} width={6} height={7.5} rx={3} fill={i % 2 ? "#26323E" : "#FFD27A"} opacity={0.85} />)}
        </g>
      </g>

      {/* fire in the tear: glow, core, flames streaming back */}
      <ellipse cx={350} cy={98} rx={60} ry={44} fill="url(#e5fire)" style={{ mixBlendMode: "screen" }} />
      {[[348, 84, 140, -26, 22], [352, 98, 116, -16, 18], [346, 112, 84, -6, 14]].map(([cx, cy, len, ang, th], i) => (
        <path key={i} d={`M${cx} ${cy - th / 2} C${cx + len * 0.35} ${cy - th} ${cx + len * 0.7} ${cy - th * 0.3} ${cx + len} ${cy} C${cx + len * 0.7} ${cy + th * 0.3} ${cx + len * 0.35} ${cy + th} ${cx} ${cy + th / 2} Z`} fill="url(#e5flame)" transform={`rotate(${ang} ${cx} ${cy})`} filter="url(#e5soft)" />
      ))}
      <ellipse cx={344} cy={98} rx={16} ry={12} fill="#FFFBE0" opacity={0.95} filter="url(#e5soft)" />
      {/* debris: metal shards, motion-blurred */}
      {[[384, 150, 14, 20], [410, 60, 10, 35], [338, 158, 9, 70], [430, 128, 12, 110], [460, 172, 8, 15], [398, 34, 7, 60]].map(([cx, cy, s, r], i) => (
        <path key={i} d={`M${cx} ${cy} l${s} ${s * 0.2} l${-s * 0.3} ${s * 0.7} l${-s * 0.6} ${-s * 0.2} Z`} fill={i % 2 ? "#C9D1D9" : "#4A5560"} transform={`rotate(${r} ${cx} ${cy})`} filter="url(#e5soft)" />
      ))}
    </svg>
  );
};

// v5 seat row: a shaded 1970s triple seat (fabric backs with white headrest covers, cushions, chrome armrests, metal
// frame and legs), clearly empty, with loose belts trailing up as it falls.
const SeatRowV2: React.FC<{ x: number; y: number; w: number; rot: number }> = ({ x, y, w, rot }) => (
  <svg viewBox="0 0 240 200" width={w} style={{ position: "absolute", left: x, top: y, rotate: `${rot}deg`, overflow: "visible", filter: "drop-shadow(0 10px 12px rgba(0,0,0,0.45))" }}>
    <defs>
      <linearGradient id="s5back" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stopColor="#4E7AA8" />
        <stop offset="55%" stopColor="#355E8C" />
        <stop offset="100%" stopColor="#1E3B5E" />
      </linearGradient>
      <linearGradient id="s5cush" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="#5C88B5" />
        <stop offset="100%" stopColor="#24456B" />
      </linearGradient>
      <linearGradient id="s5chrome" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="#F4F7FA" />
        <stop offset="50%" stopColor="#9AA6B2" />
        <stop offset="100%" stopColor="#4D5762" />
      </linearGradient>
      <linearGradient id="s5cover" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stopColor="#F3EFE6" />
        <stop offset="100%" stopColor="#C9C2B4" />
      </linearGradient>
    </defs>
    {/* loose belts trailing upward */}
    {[0, 1, 2].map((i) => (
      <path key={`b${i}`} d={`M${34 + i * 62} ${118 - i * 6} q-8 -30 4 -58`} stroke="#6B7580" strokeWidth={4} fill="none" strokeLinecap="round" />
    ))}
    {[0, 1, 2].map((i) => (
      <g key={i} transform={`translate(${i * 62} ${i * -6})`}>
        {/* backrest with seams */}
        <path d="M12 26 C12 18 18 14 26 14 L44 14 C52 14 56 18 56 26 L56 124 L12 124 Z" fill="url(#s5back)" />
        <line x1={34} y1={46} x2={34} y2={120} stroke="#1A3352" strokeWidth={1.5} opacity={0.6} />
        <path d="M14 70 L54 70" stroke="#1A3352" strokeWidth={1.2} opacity={0.5} />
        {/* headrest cover */}
        <path d="M15 22 C15 18 19 17 24 17 L46 17 C51 17 53 19 53 23 L53 40 L15 40 Z" fill="url(#s5cover)" />
        {/* cushion */}
        <path d="M6 120 C6 114 10 112 16 112 L62 112 C68 112 70 116 70 122 L70 140 C70 146 66 148 60 148 L14 148 C8 148 6 144 6 140 Z" fill="url(#s5cush)" />
        <path d="M10 116 L66 116" stroke="#8FB2D6" strokeWidth={1.5} opacity={0.6} />
        {/* chrome armrest */}
        <rect x={54} y={98} width={12} height={5} rx={2.5} fill="url(#s5chrome)" />
        <rect x={58} y={102} width={4} height={14} fill="url(#s5chrome)" />
        {/* buckle */}
        <rect x={30} y={112} width={9} height={5} rx={1.5} fill="url(#s5chrome)" />
      </g>
    ))}
    {/* frame and legs */}
    <rect x={0} y={150} width={196} height={9} rx={4} fill="url(#s5chrome)" />
    <path d="M22 158 L18 190 L28 190 L30 158 Z" fill="url(#s5chrome)" />
    <path d="M160 152 L156 184 L166 184 L168 152 Z" fill="url(#s5chrome)" />
    <rect x={14} y={188} width={20} height={4} rx={2} fill="#4D5762" />
    <rect x={152} y={182} width={20} height={4} rx={2} fill="#4D5762" />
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
    {p.bright ? (
      // the canopy and river lifted (a brighter copy masked in below the horizon); the sky left as it is so the
      // aircraft's white halo still separates from it
      <Img src={staticFile(`${S}T04_storm-canopy_CANOPY_FALL-6.6s.jpg`)} style={{ position: "absolute", left: -40, top: -10, width: 1360, height: 765, objectFit: "cover", filter: "brightness(1.75) contrast(1.12) saturate(1.65)", WebkitMaskImage: "linear-gradient(180deg, transparent 0%, transparent 27%, #000 42%, #000 100%)" }} />
    ) : null}
    {/* the storm sky lifted so the aircraft reads; the canopy kept deep (bright: no darkening at the bottom) */}
    <AbsoluteFill style={{ background: p.bright
      ? "linear-gradient(180deg, rgba(200,215,230,0.28) 0%, rgba(200,215,230,0.08) 22%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 100%)"
      : "linear-gradient(180deg, rgba(200,215,230,0.28) 0%, rgba(200,215,230,0.08) 22%, rgba(0,0,0,0) 30%, rgba(0,10,4,0.25) 100%)" }} />
    {/* a lightning bolt in the cloud behind the aircraft */}
    {p.cinema ? (
      <RealBolt />
    ) : (
      <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
        <path d="M1210 0 L1170 70 L1192 74 L1140 160 L1162 162 L1120 240" fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinejoin="round" style={{ filter: "drop-shadow(0 0 10px #CFE3FF) drop-shadow(0 0 22px #9CC2FF)" }} />
      </svg>
    )}
    {p.cinema ? (
      // darker storm behind the metal aircraft so it separates on a phone
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 34% 26% at 76% 14%, rgba(8,12,18,0.6) 0%, rgba(8,12,18,0.3) 55%, rgba(0,0,0,0) 100%)" }} />
    ) : null}
    {p.cinema ? <ElectraV5 x={712} y={14} w={515} rot={-6} /> : <ElectraV4 x={640} y={10} w={540} rot={-6} />}
    {p.cinema ? <SeatRowV2 x={830} y={286} w={196} rot={-24} /> : <SeatRow x={830} y={290} w={190} rot={-24} />}
    {[0, 1, 2].map((i) => (
      <div key={i} style={{ position: "absolute", left: 905 + i * 34, top: 200 + i * 8, width: 5, height: 90, borderRadius: 4, background: "linear-gradient(180deg, rgba(255,255,255,0), rgba(255,255,255,0.9))", rotate: "-24deg" }} />
    ))}
    {/* the one focal point */}
    <div style={{ position: "absolute", left: 790, top: 260, width: 280, height: 230, borderRadius: "50%", border: `9px solid ${RED}`, boxShadow: "0 0 0 3px rgba(0,0,0,0.35), 0 0 30px rgba(232,53,43,0.5)" }} />
    {p.cinema ? <CinemaGrade /> : null}
    {p.cinema ? (
      <>
        {/* the horizon in this frame runs at y ~ 236: line 1 stands on it, line 2 hangs from it */}
        <Words lines={[p.lines[0]]} accent={p.accent} size={160} firstSize={230} left={40} top={28} color={YELLOW} />
        <Words lines={[p.lines[1]]} accent={p.accent} size={160} left={40} top={254} color={YELLOW} />
      </>
    ) : (
      <Words lines={p.lines} accent={p.accent} size={165} left={46} top={190} color={YELLOW} />
    )}
  </AbsoluteFill>
);

// A natural-looking bolt (v6b, creator 9 Dec: "make the thunder a bit realistic"): a jagged main channel made by
// seeded midpoint displacement, thin forking branches, a white core inside a blue glow, and the cloud lit around it.
type Pt = [number, number];
const rng = (seed: number) => () => {
  seed = (seed * 16807) % 2147483647;
  return seed / 2147483647;
};
const jag = (a: Pt, b: Pt, depth: number, amp: number, r: () => number): Pt[] => {
  if (depth === 0) return [a, b];
  const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
  const nx = -(b[1] - a[1]) / len, ny = (b[0] - a[0]) / len;
  const off = (r() - 0.5) * amp * len;
  const m: Pt = [(a[0] + b[0]) / 2 + nx * off, (a[1] + b[1]) / 2 + ny * off];
  return [...jag(a, m, depth - 1, amp, r).slice(0, -1), ...jag(m, b, depth - 1, amp, r)];
};
const toD = (pts: Pt[]) => pts.map((q, i) => `${i ? "L" : "M"}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(" ");
const RealBolt: React.FC = () => {
  const r = rng(508);
  const main = jag([1232, -20], [1128, 250], 6, 0.42, r);
  const branches: { d: string; w: number }[] = [];
  [10, 22, 33, 45].forEach((i, k) => {
    const s = main[i];
    const dir = k % 2 ? 1 : -1;
    const e: Pt = [s[0] + dir * (40 + r() * 50), s[1] + 45 + r() * 45];
    const br = jag(s, e, 4, 0.5, r);
    branches.push({ d: toD(br), w: 2.2 - k * 0.25 });
    if (k === 1) branches.push({ d: toD(jag(br[8], [br[8][0] + 30, br[8][1] + 35], 3, 0.5, r)), w: 1.1 });
  });
  const d = toD(main);
  return (
    <>
      {/* the cloud lit by the strike */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 22% 30% at 94% 8%, rgba(200,220,255,0.55) 0%, rgba(150,180,255,0.18) 50%, rgba(0,0,0,0) 100%)", mixBlendMode: "screen" }} />
      <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <defs>
          <filter id="boltGlowWide" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" /></filter>
          <filter id="boltGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" /></filter>
        </defs>
        <g fill="none" strokeLinejoin="round" strokeLinecap="round">
          <path d={d} stroke="#8FB4FF" strokeWidth={22} opacity={0.55} filter="url(#boltGlowWide)" />
          {branches.map((b, i) => <path key={`g${i}`} d={b.d} stroke="#9CC2FF" strokeWidth={b.w * 4} opacity={0.5} filter="url(#boltGlow)" />)}
          <path d={d} stroke="#CFE0FF" strokeWidth={10} opacity={0.95} filter="url(#boltGlow)" />
          {branches.map((b, i) => <path key={`c${i}`} d={b.d} stroke="#F4F8FF" strokeWidth={b.w * 1.3} opacity={0.9} />)}
          <path d={d} stroke="#FFFFFF" strokeWidth={4.2} />
        </g>
      </svg>
    </>
  );
};

// Film look for thumbnail A (under the words, over everything else).
const CinemaGrade: React.FC<{ face?: boolean }> = ({ face }) => (
  <>
    {/* teal in the shadows, warmth in the highlights */}
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #1d4f63 0%, #1d4f63 30%, #0f3d3a 100%)", mixBlendMode: "soft-light", opacity: face ? 0.4 : 0.55 }} />
    {face ? (
      // C: warm sun where the rays break through the canopy, and a warm key on her face
      <>
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 30% 30% at 67% 20%, rgba(255,200,120,0.75) 0%, rgba(255,160,80,0.2) 55%, rgba(0,0,0,0) 100%)", mixBlendMode: "screen" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 22% 30% at 24% 40%, rgba(255,170,110,0.35) 0%, rgba(0,0,0,0) 100%)", mixBlendMode: "soft-light" }} />
      </>
    ) : (
      <>
        {/* last light breaking along the horizon behind the words */}
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 16% at 32% 33%, rgba(255,175,95,1) 0%, rgba(255,120,50,0.45) 50%, rgba(0,0,0,0) 100%)", mixBlendMode: "screen" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 30% at 32% 33%, rgba(255,150,70,0.5) 0%, rgba(0,0,0,0) 100%)", mixBlendMode: "overlay" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 30% 22% at 76% 13%, rgba(255,140,60,0.35) 0%, rgba(0,0,0,0) 100%)", mixBlendMode: "screen" }} />
      </>
    )}
    {/* vignette */}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 70% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,6,10,0.6) 100%)" }} />
    {/* film grain */}
    <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: 0.35 }}>
      <filter id="t04grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={7} /><feColorMatrix type="saturate" values="0" /></filter>
      <rect width={1280} height={720} filter="url(#t04grain)" />
    </svg>
  </>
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
    {/* v4 (creator 8 Dec): the lone lupuna read calm, like a travel photo. Now real, dense, dark forest (the film's own
        Pexels footage, illustrative): "creek" = tangled jungle creek (s68, Tom Fisk); "up" = looking up through tall
        trunks (s91b, Saulo Nulo). Graded dark, cool and closed-in, vignette toward the edges. */}
    {(p.forest ?? "lupuna") === "lupuna" ? (
      <Img src={staticFile(`${S}M06g_Panguana-Lupuna-2004-1.jpg`)} style={{ position: "absolute", left: 360, top: 0, width: 920, height: 720, objectFit: "cover", objectPosition: "50% 40%", filter: "saturate(1.3) contrast(1.08)" }} />
    ) : (
      <>
        <Img
          src={staticFile(p.forest === "creek" ? `${S}T04_forest-creek_s68-8s.jpg` : `${S}T04_forest-up_s91b-10s.jpg`)}
          style={{
            position: "absolute", left: 300, top: 0, width: 980, height: 720, objectFit: "cover",
            objectPosition: p.forest === "creek" ? "40% 50%" : "50% 30%",
            filter: p.bright
              ? "brightness(1.12) contrast(1.22) saturate(1.35) hue-rotate(4deg)"
              : p.forest === "creek" ? "brightness(0.62) contrast(1.35) saturate(0.85) hue-rotate(8deg)" : "brightness(0.68) contrast(1.4) saturate(0.9) hue-rotate(10deg)",
          }}
        />
        <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 75% at 72% 45%, rgba(0,0,0,0) 35%, rgba(0,8,4,${p.bright ? 0.4 : 0.75}) 100%)` }} />
        <AbsoluteFill style={{ background: p.bright
          ? "radial-gradient(ellipse 42% 38% at 66% 72%, rgba(0,12,6,0.55) 0%, rgba(0,12,6,0.3) 60%, rgba(0,0,0,0) 100%)"
          : "linear-gradient(180deg, rgba(0,10,6,0.35) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 55%, rgba(0,8,4,0.55) 100%)" }} />
      </>
    )}
    {/* Juliane Koepcke, 2019, at the ceremony in Lima (real photo, respectful) on the left */}
    <div style={{ position: "absolute", left: 0, top: 0, width: 560, height: 720, overflow: "hidden", WebkitMaskImage: "linear-gradient(90deg, #000 78%, transparent 100%)" }}>
      <Img src={staticFile(`${S}M12b_Koepcke_2019_46616983225_cropped.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 22%", filter: p.cinema ? "contrast(1.12) brightness(1.02) saturate(0.95)" : "contrast(1.05) brightness(1.05)" }} />
      {p.cinema ? (
        // the press-room background (flag, wood panel) sunk into forest-dark so only she remains
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 48% 62% at 56% 42%, rgba(0,0,0,0) 55%, rgba(4,18,10,0.92) 100%), linear-gradient(90deg, rgba(4,18,10,0.85) 0%, rgba(4,18,10,0) 30%)" }} />
      ) : null}
    </div>
    {p.cinema ? <CinemaGrade face /> : null}
    <Words lines={p.lines} accent={p.accent} size={170} left={520} top={360} color={YELLOW} />
  </AbsoluteFill>
);

export const Thumb04: React.FC<Thumb04Props> = (p) =>
  p.variant === "seat" ? <SeatThumb {...p} /> : p.variant === "map" ? <MapThumb {...p} /> : <FaceThumb {...p} />;
