// Episode 04 geography. PURE DATA (no React): items04.ts and scripts/render-ep04.mjs load it.
//
// trek_base.jpg (scripts/ep04-topo-mosaic.ps1) is the J632 1:100,000 mosaic cropped to
// lon -75.72..-74.53, lat -9.11..-9.77, so a place maps to frame fractions linearly.
export const TREK_BOUNDS = { lonW: -75.72, lonE: -74.53, latN: -9.11, latS: -9.77 } as const;
export const TREK_SRC = "episodes/04/map/trek_base.jpg";
// km per frame width (for rings and distances): 1.19° of longitude at ~9.4°S.
export const TREK_KM_WIDE = 1.19 * 111.32 * Math.cos((9.4 * Math.PI) / 180);

export type LonLat = [number, number];

export const lonLat = (lon: number, lat: number): [number, number] => [
  (lon - TREK_BOUNDS.lonW) / (TREK_BOUNDS.lonE - TREK_BOUNDS.lonW),
  (TREK_BOUNDS.latN - lat) / (TREK_BOUNDS.latN - TREK_BOUNDS.latS),
];

// Places [lon, lat]. "approx." where not exact; every one is drawn as a soft zone or a label,
// never a surveyed pin.
export const PLACES = {
  // de.wikipedia infobox, uncited (sources.md S38): drawn ONLY as "crash area (approx.)".
  crash: [-75.45, -9.675] as LonLat,
  panguana: [-74.93, -9.62] as LonLat,
  puertoInca: [-74.97, -9.37] as LonLat,
  // Her shelter / the forest workers' camp: on the Río Shebonya (the sheet's drawn river,
  // under its "Río Shebonya" label). Exact spot not known: illustrative.
  shelter: [-75.085, -9.184] as LonLat,
  // Off the trek map (north): drawn as an edge arrow.
  tournavista: [-74.7, -8.93] as LonLat,
  pucallpa: [-74.55, -8.38] as LonLat,
  lima: [-77.04, -12.05] as LonLat,
};

// Rivers traced from the sheets (lon, lat), upstream -> downstream.
export const RIVERS = {
  // Río Shebonya, its lower course as drawn on Sungaroyacu 1852, to the Pachitea.
  shebonya: [
    [-75.17, -9.274],
    [-75.114, -9.213],
    [-75.096, -9.189],
    [-75.075, -9.178],
    [-75.035, -9.181],
    [-74.985, -9.18],
  ] as LonLat[],
  // Río Pachitea from the Shebonya mouth north to the map's top edge (toward Tournavista).
  pachiteaNorth: [
    [-74.985, -9.18],
    [-74.96, -9.15],
    [-74.945, -9.125],
    [-74.93, -9.1],
  ] as LonLat[],
};

// A schematic "her creek" near the crash zone for DIAGRAMS only (shots.md: the three-line
// diagram, the water line). Not her route: her route is not known.
export const CREEK_DIAGRAM: LonLat[] = [
  [-75.43, -9.655],
  [-75.405, -9.63],
  [-75.375, -9.612],
  [-75.345, -9.585],
  [-75.315, -9.56],
];
