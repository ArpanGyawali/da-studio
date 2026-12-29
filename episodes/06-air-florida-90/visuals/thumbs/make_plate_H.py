"""Plate H (main thumbnail): the creator's Gemini picture, an illustration. More sky on top, film grade, warm light on the ring.
make_plate_H.py SRC OUT.jpg"""
import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
src,out=sys.argv[1:3]
a=np.asarray(Image.open(src).convert('RGB')).astype(float); H,W=a.shape[:2]; X=60
def soft(draw,blur):
    m=Image.new('L',(W,H),0); draw(ImageDraw.Draw(m)); return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)))[...,None]/255
# the nearest swimmer gets dark hair, so he does not look like the man in the suit
h=soft(lambda d:d.polygon([(346,492),(347,479),(354,472),(366,470),(379,472),(387,479),(388,485),(376,481),(363,482),(354,487),(351,497)],fill=255),1.3)
tone=a.mean(2,keepdims=True)*0.22+np.array([9,9,11]); a=a*(1-h)+tone*h
# more sky: the top 40 rows mirrored; where the fin reaches the edge, sky from both sides of it
s=a[:40][::-1].copy(); L,R=1100,1215; l=s[:,L-40:L].mean((0,1)); q=s[:,R:R+40].mean((0,1)); w=np.linspace(0,1,R-L)[None,:,None]
s[:,L:R]=l*(1-w)+q*w
ext=np.stack([np.asarray(Image.fromarray(s[...,c].astype('float32')).resize((W,X),Image.BICUBIC)) for c in range(3)],2)
rng=np.random.default_rng(6); ext[:,L:R]+=rng.normal(0,0.5,(X,R-L,1))
o=Image.fromarray(np.clip(np.concatenate([ext,a])[:H],0,255).astype('uint8')).resize((1920,1080),Image.LANCZOS)
f=np.asarray(o).astype(float)/255; f=np.clip((f**0.88-0.03)*1.08,0,1)
warm=np.clip((f[...,0]-f[...,2])*4,0,1)[...,None]; f=np.clip(f*(1+warm*np.array([.22,.10,-.04])),0,1)
yy,xx=np.mgrid[0:1080,0:1920]; glow=np.exp(-(((xx-920)/330)**2+((yy-630)/230)**2))[...,None]; f=np.clip(f*(1+glow*np.array([.32,.21,.08])),0,1)
Image.fromarray((f*255).astype('uint8')).filter(ImageFilter.UnsharpMask(2,60,2)).save(out,quality=95)