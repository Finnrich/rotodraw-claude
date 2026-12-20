import sys,numpy as np,pickle
from svgelements import SVG,Path,Rect,Text,Shape
from shapely.geometry import Polygon,Point
from shapely.validation import explain_validity
def load(fn,step):
    out=[]
    for e in SVG.parse(fn,reify=True).elements():
        if isinstance(e,Text): print('TEXT',e.text,e.transform)
        if not isinstance(e,Shape): continue
        r=[]
        for sp in Path(e).as_subpaths():
            sp=Path(sp); n=max(16,int(sp.length(error=1e-3)/step))
            if isinstance(e,Rect): pts=[(g.end.x,g.end.y) for g in sp if g.end is not None][:4]
            else: pts=[(q.x,q.y) for q in (sp.point(t) for t in np.linspace(0,1,n,endpoint=False))]
            r.append(pts)
        out.append((type(e).__name__,r))
    return out
d=load(sys.argv[1],1.0); t=load(sys.argv[2],.5); pickle.dump((d,t),open(sys.argv[3],'wb'))
for k,r in d:
    for i,p in enumerate(r):
        q=Polygon(p); b=q.buffer(0); print(i,len(p),round(b.area),np.round(b.bounds).tolist(),explain_validity(q)[:60])
for k,r in t: 
    q=[Polygon(p) for p in r]; c=q[0].centroid; print(k,len(r),round(Point(1000,1000).distance(c)),round(np.degrees(np.arctan2(c.x-1000,1000-c.y))%360,1),round(sum(x.area for x in q)),all(x.is_valid for x in q))
