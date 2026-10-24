"""Remove the printed labels from Tom Patterson's CC0 Everest relief map.

The map (https://commons.wikimedia.org/wiki/File:Everest-3D-Map-Type-EN.jpg, CC0)
prints names and altitudes that clash with our own overlay, so we inpaint the
text inside hand-placed boxes. Run with any Python that has OpenCV, e.g.
  /data/gpfs/projects/punim0406/anaconda3/envs/medsam2/bin/python scripts/clean-map.py SRC.jpg OUT.jpg
SRC is the original 5000x3750 download; OUT goes to public/episodes/01/everest-3d-map-clean.jpg.
"""
import sys

import cv2
import numpy as np

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
H, W = im.shape[:2]
s = W / 1250  # boxes were measured on a 1250 px wide preview
boxes = [(85,40,420,140),(845,20,905,60),(535,180,672,249),(390,225,480,258),(428,255,545,292),(666,240,714,287),(756,226,842,267),(893,236,962,272),(985,155,1075,262),(288,310,352,347),(328,348,422,412),(288,400,362,452),(590,313,617,417),(913,326,1002,367),(1003,353,1067,387),(1128,238,1212,412),(848,398,922,437),(3,398,167,507),(158,463,224,532),(698,418,752,582),(1083,443,1242,507),(18,523,242,582),(1013,518,1172,547),(528,583,577,614),(388,598,472,634),(623,598,692,642),(28,568,422,712),(998,598,1202,632),(143,670,227,707),(353,670,412,707),(1178,683,1237,714),(543,730,602,767),(613,728,697,767),(768,748,1112,842),(808,818,862,870),(898,818,962,857),(283,748,452,882),(8,788,202,937),(808,858,982,937),(988,843,1092,937)]
px = im.astype(np.int32)
b, g, r = px[..., 0], px[..., 1], px[..., 2]
lum = 0.299 * r + 0.587 * g + 0.114 * b
# Dark label text, or the map's blue glacier names.
textlike = ((lum < 90) | ((b > r + 40) & (b > 90) & (lum < 200))).astype(np.uint8)
mask = np.zeros((H, W), np.uint8)
for x0, y0, x1, y1 in boxes:
    X0, Y0, X1, Y1 = [int(v * s) for v in (x0, y0, x1, y1)]
    mask[Y0:Y1, X0:X1] = textlike[Y0:Y1, X0:X1]
mask = cv2.dilate(mask * 255, np.ones((9, 9), np.uint8), iterations=1)
cv2.imwrite(out, cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA), [cv2.IMWRITE_JPEG_QUALITY, 90])
