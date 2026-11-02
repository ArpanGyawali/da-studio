import React from "react";
import { AbsoluteFill } from "remotion";
import { DATA_FONT } from "../brand/theme";

// Review-only mock of a phone Shorts player UI (generic shapes, no platform logos):
// top icons, right-hand button column, channel row, title, related-video link and the
// progress bar. Positions approximate YouTube Shorts on a 1080x1920 frame, so stills show
// how much of the frame is really free. Never part of an upload render.

const W = "#FFFFFF";
const label: React.CSSProperties = { fontFamily: DATA_FONT, fontWeight: 600, fontSize: 30, color: W, textAlign: "center", marginTop: 8, textShadow: "0 1px 4px rgba(0,0,0,0.8)" };

const Btn: React.FC<{ y: number; text: string; path: string }> = ({ y, text, path }) => (
  <div style={{ position: "absolute", left: 950, top: y, width: 110, display: "flex", flexDirection: "column", alignItems: "center" }}>
    <div style={{ width: 96, height: 96, borderRadius: 48, background: "rgba(40,40,40,0.55)", display: "flex", alignItems: "center", justifyContent: "center" }}>
      <svg width="52" height="52" viewBox="0 0 24 24">
        <path d={path} fill={W} />
      </svg>
    </div>
    <div style={label}>{text}</div>
  </div>
);

const THUMB = "M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 8 6 8.5 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z";
const THUMB_DN = "M22 3h-4v12h4V3zM2 14c0 1.1.9 2 2 2h6.3l-1 4.6v.3c0 .4.2.8.4 1.1l1.1 1 6.6-6.6c.4-.4.6-.9.6-1.4V5c0-1.1-.9-2-2-2H7c-.8 0-1.5.5-1.8 1.2l-3 7.1c-.1.2-.2.5-.2.7v2z";
const BUBBLE = "M21 4H3c-1.1 0-2 .9-2 2v11c0 1.1.9 2 2 2h14l4 4V6c0-1.1-.9-2-2-2z";
const SHARE = "M14 9V5l7 7-7 7v-4.1c-5 0-8.5 1.6-11 5.1 1-5 4-10 11-11z";
const REMIX = "M4 4h7v2H6v12h5v2H4V4zm9 0h7v16h-7v-2h5V6h-5V4zM9 11h6v2H9z";

export const ShortsUiMock: React.FC<{ title: string }> = ({ title }) => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    {/* bottom shade the player draws behind its own text */}
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0) 74%, rgba(0,0,0,0.55) 100%)" }} />
    {/* top bar */}
    <div style={{ position: "absolute", left: 40, top: 70, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 44, color: W }}>Shorts</div>
    <div style={{ position: "absolute", right: 140, top: 66, width: 56, height: 56, borderRadius: 28, border: `5px solid ${W}`, boxSizing: "border-box" }} />
    <div style={{ position: "absolute", right: 56, top: 64, fontFamily: DATA_FONT, fontWeight: 900, fontSize: 56, color: W, lineHeight: 1 }}>⋮</div>
    {/* right column */}
    <Btn y={1000} text="1.2K" path={THUMB} />
    <Btn y={1160} text="Dislike" path={THUMB_DN} />
    <Btn y={1320} text="86" path={BUBBLE} />
    <Btn y={1480} text="Share" path={SHARE} />
    <Btn y={1640} text="Remix" path={REMIX} />
    <div style={{ position: "absolute", left: 962, top: 1800, width: 84, height: 84, borderRadius: 12, background: "#3A4658", border: `3px solid ${W}` }} />
    {/* channel row */}
    <div style={{ position: "absolute", left: 40, top: 1560, display: "flex", alignItems: "center", gap: 18 }}>
      <div style={{ width: 72, height: 72, borderRadius: 36, background: "#C9D5E1" }} />
      <div style={{ fontFamily: DATA_FONT, fontWeight: 700, fontSize: 34, color: W }}>@DecisionAltitude</div>
      <div style={{ padding: "10px 24px", borderRadius: 30, background: W, fontFamily: DATA_FONT, fontWeight: 700, fontSize: 30, color: "#0F0F0F" }}>Subscribe</div>
    </div>
    {/* title */}
    <div style={{ position: "absolute", left: 40, top: 1660, width: 860, fontFamily: DATA_FONT, fontWeight: 500, fontSize: 34, lineHeight: 1.3, color: W, overflow: "hidden", maxHeight: 88 }}>{title}</div>
    {/* related video link */}
    <div style={{ position: "absolute", left: 40, top: 1770, width: 860, height: 76, borderRadius: 14, background: "rgba(40,40,40,0.75)", display: "flex", alignItems: "center", gap: 16, padding: "0 20px", boxSizing: "border-box" }}>
      <svg width="40" height="40" viewBox="0 0 24 24">
        <path d="M8 5v14l11-7z" fill={W} />
      </svg>
      <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 30, color: W, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>Everest 1996: The Rule That Should Have Saved Them</div>
    </div>
    {/* progress bar */}
    <div style={{ position: "absolute", left: 0, bottom: 0, width: "100%", height: 6, background: "rgba(255,255,255,0.3)" }} />
    <div style={{ position: "absolute", left: 0, bottom: 0, width: "38%", height: 6, background: "#FF0033" }} />
  </AbsoluteFill>
);
