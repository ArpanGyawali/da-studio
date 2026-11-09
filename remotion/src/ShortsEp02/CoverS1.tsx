import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { DATA_FONT } from "../brand/theme";
import { HILAREE_SRC, NoticeCard, Pill } from "../Thumbs/ThumbsEp02";
import { stroke } from "./cards";
import { C, V } from "./layout";

// Short ① cover v2 (creator-approved 9 Nov 2026): her REAL photo (World Economic Forum, CC BY 3.0; Commons
// "Hilaree Nelson (cropped).jpg") in B&W, close on her face in the upper-middle; the 23 SEP post card (same design
// as thumbnail A); "4 DAYS LATER?"; small MANASLU 2022 pill. Only crop, scale, B&W and gentle contrast on the photo.
// Safe areas: nothing above y 200, nothing below y 1520, nothing right of x 918 below y 860.
export const CoverS1: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.ink }}>
    <div style={{ position: "absolute", left: 0, top: 150, width: V.W, height: 1060, overflow: "hidden" }}>
      <Img
        src={staticFile(HILAREE_SRC)}
        style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 18%", filter: "grayscale(1) contrast(1.08) brightness(0.98)" }}
      />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,17,28,0.75) 0%, rgba(8,17,28,0) 16%, rgba(8,17,28,0) 62%, rgba(8,17,28,0.92) 92%, rgba(8,17,28,1) 100%)" }} />
    </div>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 70% at 50% 40%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.35) 100%)" }} />
    <div style={{ position: "absolute", left: 64, top: 214, transform: "scale(1.25)", transformOrigin: "0 0" }}>
      <Pill style={{ left: 0, top: 0 }} />
    </div>
    <div style={{ position: "absolute", left: 64, top: 860, width: 540, transform: "scale(1.5)", transformOrigin: "0 0" }}>
      <NoticeCard date="23 SEP" style={{ left: 0, top: 0 }} />
    </div>
    {/* the question (creator, 10 Nov): the thumbnail-D pill, ~2x, on its own line under "4 DAYS LATER?" */}
    <div style={{ position: "absolute", left: 64, top: 1404, padding: "12px 30px 15px", borderRadius: 999, background: C.orange, boxShadow: "0 6px 18px rgba(0,0,0,0.5)", fontFamily: DATA_FONT, fontWeight: 900, fontSize: 60, letterSpacing: 2, color: C.ink, whiteSpace: "nowrap" }}>
      WHAT CHANGED?
    </div>
    <div style={{ position: "absolute", left: 56, top: 1150, width: 900 }}>
      {[
        ["4 DAYS", C.orange],
        ["LATER?", C.white],
      ].map(([t, col]) => (
        <div key={t} style={{ fontFamily: DATA_FONT, fontWeight: 900, fontSize: 120, lineHeight: 0.95, letterSpacing: -4, color: col, whiteSpace: "nowrap", ...stroke(120) }}>
          {t}
        </div>
      ))}
    </div>
  </AbsoluteFill>
);
