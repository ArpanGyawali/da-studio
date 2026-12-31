import pathlib,numpy as np
from PIL import Image,ImageOps
E=pathlib.Path(r"E:\Arpan_yt_extra\da-studio\episodes\07-mcnish-endurance"); O=pathlib.Path(r"E:\Arpan_yt_extra\da-studio\remotion\public\episodes\07\photos")
# box in the SCAN's own fractions, chosen to leave out the page border and the library stamp; turn = quarter turn clockwise
B={165:(.21,.08,.90,.90),139:(.18,.07,.87,.9),153:(.21,.08,.90,.90),76:(.08,.10,.90,.87),173:(.23,.07,.94,.89),144:(.09,.08,.87,.89),97:(.10,.11,.90,.91),77:(.06,.10,.86,.86),119:(.08,.11,.92,.79),138:(.21,.07,.90,.89),96:(.08,.07,.83,.9),172:(.18,.07,.84,.9),145:(.21,.08,.92,.9),152:(.07,.17,.87,.9),164:(.16,.08,.83,.9),125:(.17,.08,.90,.9),178:(.22,.07,.89,.9),195:(.24,.08,.94,.9),205:(.18,.07,.89,.88),220:(.21,.08,.90,.9),226:(.09,.09,.83,.9),221:(.12,.07,.92,.81),244:(.285,.1,.83,.875),262:(.15,.16,.88,.84),263:(.21,.09,.92,.91),288:(.11,.14,.86,.87),289:(.21,.1,.93,.89),296:(.05,.06,.92,.86),279:(.11,.16,.95,.9),329:(.16,.07,.83,.92)}
up={119,279}
def crop(im,b): w,h=im.size; return im.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)))
for k,b in B.items():
    im=crop(Image.open(E/f"footage/south1919/leaf{k}.jpg").convert("L"),b)
    if k not in up: im=im.transpose(Image.ROTATE_270)
    if k!=296: im=ImageOps.autocontrast(im,cutoff=(.4,.4))
    im.save(O/f"s1919_{k:03d}.jpg",quality=92)
P={"21_shackleton":None,"04_mcnish_small":None,"12_patience":None,"03_group":(0,.1,1,1),"08_heeled":None,"07_flashlight":(.045,.07,.92,.9),"10_last_moments":(.01,.04,.99,.97),"06_cat_b":None,"20_caird_wellcome":None,"16_boats_beach":(.05,.04,.96,.96),"14_launch":None,"13_farewell":(.05,.06,.94,.94),"20_caird_today":None,"15_yelcho":(.06,.09,.93,.92),"19_grave":None,"19_grave_cat":None}
for k,b in P.items():
    f=next((E/"footage/photos").glob(k+".*")); im=Image.open(f).convert("RGB")
    if b: im=crop(im,b)
    im.thumbnail((2600,2600)); im.save(O/(k+".jpg"),quality=92)
# snow seen from above: fractal noise, lit from the low sun
rng=np.random.default_rng(7); H,W=1600,2560
def noise(sx,sy):
    a=rng.random((H//sy+3,W//sx+3)).astype("f4"); return np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC))
h=sum(noise(int(520/2**i)+2,int(150/2**i)+2)*(.55**i) for i in range(7)); gy,gx=np.gradient(h); l=np.clip(.62+gx*9+gy*5.5,0,1); l=l*.8+.2*(h-h.min())/(h.max()-h.min())
base=np.stack([150+100*l,170+80*l,190+58*l],-1); base+=rng.normal(0,2.2,(H,W,1)); Image.fromarray(np.clip(base,0,255).astype("u1")).save(O/"snow_top.jpg",quality=90)
rngp=rng; p=sum(noise(int(300/2**i)+2,int(300/2**i)+2)*(.6**i) for i in range(7)); p=(p-p.min())/(p.max()-p.min()); Image.fromarray(np.clip(np.stack([214+30*p,200+30*p,170+32*p],-1)+rng.normal(0,2,(H,W,1)),0,255).astype("u1")).save(O/"paper.jpg",quality=90)
# proof sheet
fs=sorted(O.glob("s1919*.jpg")); sh=Image.new("RGB",(1920,1500))
for i,f in enumerate(fs+[O/"snow_top.jpg"]):
    im=Image.open(f).convert("RGB"); im.thumbnail((316,245)); sh.paste(im,(i%6*320,i//6*250))
sh.save(pathlib.Path(__file__).parent/"proof.jpg",quality=85); print(len(fs))
