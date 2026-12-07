import React from "react";
import { Composition, Folder } from "remotion";
import { ITEMS04, type Item04 } from "./items04";
import { COMPONENTS04 } from "./registry";

// Episode 04 (LANSA 508 · Juliane Koepcke) graphics, Studio folder Ep04-Koepcke1971.
// Every composition comes from items04.ts (pure data: id -> component, type, seconds, props;
// times in seconds from the clip's own start). The step-5 edit reads the same data from
// visuals/ep04_props.json (written by `node scripts/render-ep04.mjs props`).
//
// G1–G4 and the trials were timed 7 Dec 2026 to the VoxCPM2 English narration
// (ep04_en_v2.wav); placements are in visuals/remotion_render_notes.md §2b. The other clips
// carry default lengths; the edit trims or re-times them through `durationSeconds`.
//
// "overlay" items render with alpha (ProRes 4444 by default); "full" items as H.264.

const FPS = 30;
type P = { durationSeconds?: number };

const fullMeta = (seconds: number) => ({ props }: { props: P }) => ({
  durationInFrames: Math.max(1, Math.round((props.durationSeconds ?? seconds) * FPS)),
});
const overlayMeta = (seconds: number) => ({ props }: { props: P }) => ({
  durationInFrames: Math.max(1, Math.round((props.durationSeconds ?? seconds) * FPS)),
  defaultCodec: "prores" as const,
  defaultVideoImageFormat: "png" as const,
  defaultPixelFormat: "yuva444p10le" as const,
  defaultProResProfile: "4444" as const,
});

// Studio subfolder for an id (sorting only; ids stay flat for the edit).
const folderOf = (id: string, item: Item04) => {
  if (item.folder) return item.folder;
  if (id.startsWith("Ep04-Quote-")) return "Ep04-Quotes";
  if (id.startsWith("Ep04-Tag-")) return "Ep04-Tags";
  if (id.startsWith("Ep04-Map-") || id === "Ep04-MapFlight" || id === "Ep04-Waterline") return "Ep04-Maps";
  if (/^Ep04-(OneOf92|AltitudeDrop|CanopySection|MapBeat-)/.test(id)) return "";
  return "Ep04-Cards";
};

const one = (id: string, item: Item04) => {
  const component = COMPONENTS04[item.component];
  if (!component) throw new Error(`Ep04: no component "${item.component}" for ${id} (registry.ts)`);
  return (
    <Composition
      key={id}
      id={id}
      component={component}
      fps={FPS}
      width={1920}
      height={1080}
      durationInFrames={Math.round(item.seconds * FPS)}
      calculateMetadata={item.type === "overlay" ? overlayMeta(item.seconds) : fullMeta(item.seconds)}
      defaultProps={item.props}
    />
  );
};

export const Ep04Compositions: React.FC = () => {
  const entries = Object.entries(ITEMS04);
  const groups = new Map<string, [string, Item04][]>();
  for (const [id, item] of entries) {
    const f = folderOf(id, item);
    groups.set(f, [...(groups.get(f) ?? []), [id, item]]);
  }
  return (
    <Folder name="Ep04-Koepcke1971">
      {(groups.get("") ?? []).map(([id, item]) => one(id, item))}
      {[...groups.entries()]
        .filter(([f]) => f !== "")
        .map(([f, list]) => (
          <Folder key={f} name={f}>
            {list.map(([id, item]) => one(id, item))}
          </Folder>
        ))}
    </Folder>
  );
};
