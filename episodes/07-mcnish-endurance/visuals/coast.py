# coast lines -> small json for the maps. Natural Earth 1:10m (public domain).
import json,math,pathlib
G=pathlib.Path(__file__).parent; O=pathlib.Path(r"E:\Arpan_yt_extra\da-studio\remotion\src\Ep07Edit"); O.mkdir(exist_ok=True)
def polys(f):
    for ft in json.load(open(G/f,encoding="utf-8"))["features"]:
        g=ft["geometry"]
        for p in (g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]): yield p[0]
def simp(p,eps):   # Douglas-Peucker, iterative
    if len(p)<4: return p
    keep=[False]*len(p); keep[0]=keep[-1]=True; st=[(0,len(p)-1)]
    while st:
        a,b=st.pop(); (x1,y1),(x2,y2)=p[a],p[b]; L=math.hypot(x2-x1,y2-y1); best,k=0,0
        for i in range(a+1,b):
            x,y=p[i]; d=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L>1e-9 else math.hypot(x-x1,y-y1)
            if d>best: best,k=d,i
        if best>eps: keep[k]=True; st+=[(a,k),(k,b)]
    return [q for q,z in zip(p,keep) if z]
def clip(p,b):   # Sutherland-Hodgman to a lon/lat box
    for ax,v,s in ((0,b[0],1),(0,b[2],-1),(1,b[1],1),(1,b[3],-1)):
        o=[]
        for i in range(len(p)):
            A,B=p[i-1],p[i]; ia,ib=s*(A[ax]-v)>=0,s*(B[ax]-v)>=0
            if ia!=ib:
                t=(v-A[ax])/(B[ax]-A[ax]); o.append((A[0]+t*(B[0]-A[0]),A[1]+t*(B[1]-A[1])))
            if ib: o.append(tuple(B))
        p=o
        if not p: break
    return p
land=[[tuple(q[:2]) for q in p] for p in polys("ne_10m_land.geojson")]; shelf=[[tuple(q[:2]) for q in p] for p in polys("ne_10m_antarctic_ice_shelves_polys.geojson")]
out={}
for name,box,eps,mn in (("weddell",(-75,-80,-15,-50),.03,.05),("georgia",(-39.5,-55.5,-34.5,-53.5),.004,.004)):
    lat0=(box[1]+box[3])/2
    for kind,src in (("land",land),("shelf",shelf)):
        r=[]
        for p in src:
            if max(q[0] for q in p)<box[0] or min(q[0] for q in p)>box[2] or max(q[1] for q in p)<box[1] or min(q[1] for q in p)>box[3]: continue
            c=simp(clip(p,box),eps)
            if len(c)>3 and max(q[0] for q in c)-min(q[0] for q in c)>mn: r.append([[round(x,3),round(y,3)] for x,y in c])
        out[f"{name}_{kind}"]=r
r=[]   # the whole continent, polar view, unit = degrees from the pole
for kind,src in (("land",land),("shelf",shelf)):
    r=[]
    for p in src:
        if max(q[1] for q in p)>-58 and min(q[1] for q in p)>-62: continue
        if max(q[1] for q in p)>-55: continue
        c=simp([((90+y)*math.sin(math.radians(x)),-(90+y)*math.cos(math.radians(x))) for x,y in p if y>-89.5],.06)
        if len(c)>5 and max(q[0] for q in c)-min(q[0] for q in c)>.3: r.append([[round(x,2),round(y,2)] for x,y in c])
    out[f"polar_{kind}"]=r
(O/"coast07.json").write_text(json.dumps(out,separators=(",",":"))); print({k:(len(v),sum(map(len,v))) for k,v in out.items()},(O/"coast07.json").stat().st_size)
