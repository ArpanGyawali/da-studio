import sys, os
from PIL import Image, ImageDraw, ImageFont
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
k = im.width / 1280.0
font = ImageFont.truetype(r"C:\Windows\Fonts\ariblk.ttf", int(46*k))
dr = ImageDraw.Draw(im)
t = "TRUE STORY \u00b7 FLIGHT 5390"
x, y, pad, sh = int(36*k), int(30*k), int(16*k), int(5*k)
b = dr.textbbox((0,0), t, font=font); w, h = b[2]-b[0], b[3]-b[1]
dr.rectangle([x+sh, y+sh, x+w+2*pad+sh, y+h+2*pad+sh], fill=(0,0,0))
dr.rectangle([x, y, x+w+2*pad, y+h+2*pad], fill=(214,28,28))
dr.text((x+pad-b[0], y+pad-b[1]), t, font=font, fill=(255,255,255))
im.save(dst, quality=92)
im.resize((320,180), Image.LANCZOS).save(dst.replace(".jpg","_320.jpg"), quality=90)
print(im.size, os.path.getsize(dst))
