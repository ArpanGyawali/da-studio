import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { z } from "zod";
import { DATA_FONT } from "../brand/theme";
import { E4 } from "./style";

// Episode 04 thumbnails (script.md "Thumbnails v6": a real photo, 0-4 words, no photo of her at 17, no wreck, no AI).
// The photo is the Río Pachitea (M09b, Arkanaperu, CC BY-SA 4.0), the river she reached; graded to dusk.
export const thumb04Schema = z.object({
  image: z.string(),
  lines: z.array(z.string()), // one or two lines of big type
  accent: z.string(), // the word drawn in amber
  focusX: z.number(), // object-position x, percent
});
export type Thumb04Props = z.infer<typeof thumb04Schema>;

export const Thumb04: React.FC<Thumb04Props> = (p) => (
  <AbsoluteFill style={{ backgroundColor: "#05080D", overflow: "hidden" }}>
    <Img
      src={staticFile(p.image)}
      style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${p.focusX}% 50%`, filter: "saturate(0.8) contrast(1.12) brightness(0.72)", scale: "1.06" }}
    />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(4,7,12,0.88) 0%, rgba(4,7,12,0.55) 42%, rgba(4,7,12,0) 70%)" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 80% at 60% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.55) 100%)" }} />
    <AbsoluteFill style={{ justifyContent: "center", paddingLeft: 70 }}>
      {p.lines.map((l, i) => (
        <div
          key={i}
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 800,
            fontSize: 150,
            lineHeight: 0.95,
            letterSpacing: -4,
            color: l === p.accent ? E4.amber : E4.ice,
            textShadow: "0 6px 30px rgba(0,0,0,0.85), 0 2px 4px rgba(0,0,0,0.9)",
          }}
        >
          {l}
        </div>
      ))}
    </AbsoluteFill>
  </AbsoluteFill>
);
