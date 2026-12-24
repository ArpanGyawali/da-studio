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

const D_PLATE = { file: "T05_inside_window.jpg", size: [1672, 941] as [number, number], crop: { x: 40, y: 30, w: 1600 }, filter: "contrast(1.28) saturate(1.12) brightness(0.97)", cold: 0.55, warm: [[596, 200, 120], [835, 320, 130]], shade: "radial-gradient(ellipse 620px 360px at 0px 720px, rgba(2,6,10,0.88) 0%, rgba(2,6,10,0.55) 55%, rgba(0,0,0,0) 100%), linear-gradient(0deg, rgba(2,5,9,0.62) 0%, rgba(0,0,0,0) 34%)", vignette: "radial-gradient(ellipse 76% 72% at 56% 40%, rgba(0,0,0,0) 50%, rgba(0,5,10,0.72) 100%)" };
const E_PLATE = { file: "T05_outside_close.jpg", size: [2000, 1125] as [number, number], crop: { x: 330, y: 40, w: 1100 }, filter: "sepia(0.16) saturate(1.3) contrast(1.24) brightness(0.98)", cold: 0.28, warm: [[640, 250, 160], [500, 470, 120]], shade: "radial-gradient(ellipse 560px 380px at 1180px 120px, rgba(8,18,28,0.62) 0%, rgba(8,18,28,0.25) 60%, rgba(0,0,0,0) 100%)", vignette: "radial-gradient(ellipse 78% 74% at 42% 50%, rgba(0,0,0,0) 52%, rgba(0,5,10,0.6) 100%)" };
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
          defaultProps={{ variant: "hands" as const, lines: ["DON'T", "LET GO"], hands: { crop: { x: 320, y: 160, w: 2400 }, flip: true, glow: [[585, 302, 70], [455, 487, 80]], sky: [1130, 47, 360, 220], words: { x: 1250, y: 596, align: "right" as const, size: 96, inline: true }, tag: { text: "17,000 FT", x: 900, y: 40 } } }}
        />
        <Still
          id="Thumb05-C2-DontLetGo-Bottom"
          component={Thumb05}
          width={1280}
          height={720}
          defaultProps={{ variant: "hands" as const, lines: ["DON'T", "LET GO"], hands: { crop: { x: 450, y: 300, w: 1900 }, flip: false, glow: [[600, 290, 75], [760, 500, 90]], sky: [80, 40, 330, 200], words: { x: 34, y: 410, align: "left" as const, size: 122 }, tag: null } }}
        />
        {/* D: inside, the creator's THUMB_inside_window plate (lead). Type only in the dark lower left. */}
        <Still id="Thumb05-D1-HesOutside" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, lines: ["HE'S", "OUTSIDE"], plateProps: { ...D_PLATE, words: { x: 34, y: 470, align: "left" as const, size: 104, lines: 2 } } }} />
        <Still id="Thumb05-D2-17000ft" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, lines: ["17,000 FT"], plateProps: { ...D_PLATE, words: { x: 34, y: 580, align: "left" as const, size: 100, lines: 1 } } }} />
        <Still id="Thumb05-D3-NoText" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, lines: [""], plateProps: { ...D_PLATE, words: null } }} />
        {/* E: outside close, THUMB_outside_close plate. Man and windows left two-thirds, type in the sky. */}
        <Still id="Thumb05-E1-DontLetGo" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, lines: ["DON'T", "LET GO"], plateProps: { ...E_PLATE, words: { x: 1250, y: 24, align: "right" as const, size: 118, lines: 2 } } }} />
        {/* Hindi-text versions of the two test thumbnails: same plate, grade and layout, only the words. */}
        <Still id="Thumb05-D1-HI" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, deva: true, lines: ["कैप्टन", "बाहर हैं"], plateProps: { ...D_PLATE, words: { x: 34, y: 376, align: "left" as const, size: 130, lines: 2 } } }} />
        <Still id="Thumb05-E1-HI" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, deva: true, lines: ["छोड़ना", "मत"], plateProps: { ...E_PLATE, words: { x: 1250, y: 18, align: "right" as const, size: 146, lines: 2 } } }} />
        <Still id="Thumb05-E2-22Minutes" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "plate" as const, lines: ["22", "MINUTES"], plateProps: { ...E_PLATE, words: { x: 1250, y: 14, align: "right" as const, size: 128, lines: 2 } } }} />
        {/* C (drawn) is parked */}
        <Still id="Thumb05-C-DontLetGo" component={Thumb05} width={1280} height={720} defaultProps={{ variant: "seat" as const, lines: ["DON'T", "LET GO"], plate: null as string | null }} />
      </Folder>
    </Folder>
  );
};
