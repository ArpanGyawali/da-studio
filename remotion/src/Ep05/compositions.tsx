import React from "react";
import { Composition, Folder, Still } from "remotion";
import { ITEMS05, type Item05 } from "./items05";
import { COMPONENTS05 } from "./registry";
import { Thumb05 } from "./Thumb05";

// Episode 05 (British Airways 5390) graphics, Studio folder Ep05-BA5390.
// Every composition comes from items05.ts (pure data: id -> component, type, seconds, props;
// times in seconds from the clip's own start). The narration is not final: each clip's
// length follows its `durationSeconds` prop, and the builds follow the `at` props.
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

const one = (id: string, item: Item05) => {
  const component = COMPONENTS05[item.component];
  if (!component) throw new Error(`Ep05: no component "${item.component}" for ${id} (registry.ts)`);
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

export const Ep05Compositions: React.FC = () => {
  const groups = new Map<string, [string, Item05][]>();
  for (const [id, item] of Object.entries(ITEMS05)) {
    const f = item.folder ?? "";
    groups.set(f, [...(groups.get(f) ?? []), [id, item]]);
  }
  return (
    <Folder name="Ep05-BA5390">
      {(groups.get("") ?? []).map(([id, item]) => one(id, item))}
      {[...groups.entries()]
        .filter(([f]) => f !== "")
        .map(([f, list]) => (
          <Folder key={f} name={f}>
            {list.map(([id, item]) => one(id, item))}
          </Folder>
        ))}
      {/* thumbnails, 1280 x 720 (render: node scripts/render-ep05.mjs thumbs) */}
      <Folder name="Ep05-Thumbs">
        <Still id="Thumb05-A1-22Minutes-Wide" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "outside" as const, lines: ["22", "MINUTES"], pw: 1800, px: 0, py: -176, size: 206, wordsAt: [44, 10] }} />
        <Still id="Thumb05-A2-22Minutes-Tight" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "outside" as const, lines: ["22", "MINUTES"], pw: 2500, px: -170, py: -376, size: 190, wordsAt: [44, 10] }} />
        <Still id="Thumb05-B-Bolt" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "bolt" as const, lines: ["0.66", "mm", "THE ONE HE FITTED"] }} />
        {/* A3: the roof still as tight as it holds up (man about a quarter of the height), no ring */}
        <Still id="Thumb05-A3-HesOutside" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "outside" as const, lines: ["HE'S", "OUTSIDE"], pw: 2200, px: 0, py: -329, size: 200, size2: 150, noRing: true, wordsAt: [40, 14] }} />
        {/* C1 / C2: the creator's hands-on-ankles still (CLIP_REVIEW.md: best thumbnail plate) */}
        <Still
          id="Thumb05-C1-DontLetGo-Right"
          component={Thumb05}
          width={1280}
          height={720}
          defaultProps={{ variant: "hands" as const, lines: ["DON'T", "LET GO"], hands: { crop: { x: 320, y: 80, w: 2400 }, flip: true, glow: [[585, 345, 70], [455, 530, 80]], sky: [1130, 90, 360, 220], words: { x: 1250, y: 330, align: "right" as const, size: 140 }, tag: { text: "17,000 FT", x: 900, y: 40 } } }}
        />
        <Still
          id="Thumb05-C2-DontLetGo-Bottom"
          component={Thumb05}
          width={1280}
          height={720}
          defaultProps={{ variant: "hands" as const, lines: ["DON'T", "LET GO"], hands: { crop: { x: 450, y: 300, w: 1900 }, flip: false, glow: [[600, 290, 75], [760, 500, 90]], sky: [80, 40, 330, 200], words: { x: 34, y: 410, align: "left" as const, size: 122 }, tag: null } }}
        />
        {/* C (drawn) is parked */}
        <Still id="Thumb05-C-DontLetGo" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "seat" as const, lines: ["DON'T", "LET GO"], plate: null as string | null }} />
      </Folder>
    </Folder>
  );
};
