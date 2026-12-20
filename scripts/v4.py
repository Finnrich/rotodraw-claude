import sys,pickle,numpy as np,shapely,trimesh,manifold3d as M
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from shapely import affinity
from svgelements import SVG,Path,Rect,Text,Shape
S,fd,fn,out=sys.argv[1:5]  # S: Ordner mit g17.txt (nur für <text>-Elemente nötig), Ablage für v3geo.pkl
def rings(e,step):
    r=[]
    for sp in Path(e).as_subpaths():
        sp=Path(sp); n=max(16,int(sp.length(error=1e-3)/step))
        r.append([(q.x,q.y) for q in (sp.point(t) for t in np.linspace(0,1,n,endpoint=False))])
    return r
def eo(rs):
    g=Polygon()
    for r in rs: g=g.symmetric_difference(Polygon(r).buffer(0))
    return g
dp=[e for e in SVG.parse(fd,reify=True).elements() if isinstance(e,Shape)]; assert len(dp)==1
dr=rings(dp[0],1.0); dpolys=[Polygon(r).buffer(0) for r in dr]
outer=max(dpolys,key=lambda p:p.area); cx,cy=outer.centroid.coords[0]
R0=np.sqrt(outer.area/np.pi); s=77.5/R0
print('outer centre',round(cx,3),round(cy,3),'R',round(R0,3),'subpaths',len(dr))
tf=lambda g:affinity.scale(affinity.translate(g,-cx,-cy),s,-s,origin=(0,0))
holes=[tf(p) for p in dpolys if p is not outer]
for h in holes:
    if h.distance(Point(0,0))<1: print('centre hole: diameter %.3f mm (circle-equiv), bounds %s'%(2*np.sqrt(h.area/np.pi),np.round(h.bounds,3)))
g17=[]
for l in open(S+'/g17.txt'):
    t,x,y=l.split()
    if int(t)&7==0: g17.append([])
    g17[-1].append((float(x)*46.825/1000,float(y)*46.825/1000))
parts=[];groups=[];nt=0
for e in SVG.parse(fn,reify=False).elements():
    tr=lambda q:tuple(e.transform.point_in_matrix_space(q))
    if isinstance(e,Rect):
        x,y,w,h=map(float,(e.x,e.y,e.width,e.height)); g=Polygon([tr(q) for q in [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]])
    elif isinstance(e,Text):
        assert e.text=='17' and abs(e.font_size-46.825)<1e-3,(e.text,e.font_size); nt+=1
        g=eo([[tr((float(e.x)+a,float(e.y)+b)) for a,b in r] for r in g17])
    elif isinstance(e,Shape):
        g=eo(rings(abs(Path(e)),.5))
    else: continue
    parts.append(g)
txt=tf(unary_union(parts)); H=unary_union(holes)
body=shapely.simplify(Point(0,0).buffer(77.5,quad_segs=256).difference(H),.002)
t2=shapely.simplify(txt.intersection(body),.002)
print('texts',nt,'holes incl centre',len(holes))
for p in shapely.get_parts(txt.difference(body)):
    if p.area>1e-3: print('  label cut',round(p.area,3),'mm2 at',np.round(p.centroid.coords[0],1))
def ext(g,h,z):
    cs=M.CrossSection([np.array(r.coords)[:-1] for p in shapely.get_parts(g) if p.geom_type=='Polygon' for p in [shapely.geometry.polygon.orient(p)] for r in [p.exterior,*p.interiors]])
    return M.Manifold.extrude(cs,h).translate((0,0,z))
WN,FLOOR,FLAT=float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])
frag0=[h for h in holes if h.distance(Point(0,0))>=1]
N=unary_union([h.difference(h.buffer(-WN/2).buffer(WN/2)) for h in frag0]).buffer(0)
N=unary_union([p for p in shapely.get_parts(N) if p.area>0.02])
steps=int(round((2-FLOOR)/.2))
V=N.buffer(FLAT+.2*steps,quad_segs=16)
for p in shapely.get_parts(t2.intersection(V)):
    if p.area>0.01: c=p.centroid; print("  label cut by valley %.2f mm2 at px (%d,%d)"%(p.area,800+c.x*742/77.5,800-c.y*742/77.5))
PR=t2.buffer(.3,quad_segs=8)
print('narrow zones',len(shapely.get_parts(N)),'valley footprint mm2',round(V.difference(H).intersection(body).area,1),'label area removed by valleys mm2',round(txt.intersection(body).intersection(V).area,2))
x=ext(body,FLOOR,0)
for k in range(steps):
    z=FLOOR+.2*k
    lay=shapely.simplify(body.difference(N.buffer(FLAT+.2*k,quad_segs=16).difference(PR)),.002)
    x=x+ext(lay,.2+ (0.001 if k<steps-1 else 0),z)
x=(x+ext(t2,.7,1.9)).simplify(.001)
pickle.dump((body,N,V.difference(PR),t2),open(S+'/v3geo.pkl','wb')); o=x.to_mesh()
trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False).export(out)
m=trimesh.load(out); c=np.unique(np.unique(m.edges_sorted,axis=0,return_counts=True)[1])
print(x.status(),'pieces',len(x.decompose()),'through-holes',x.genus(),'watertight',m.is_watertight,'winding',m.is_winding_consistent,'edgecounts',c,'tris',len(m.faces),'size',m.extents.round(3),'vol',round(m.volume),)
frag=[h for h in holes if h.distance(Point(0,0))>=1]
def width(h):
    w=0
    for k in np.arange(.2,12,.05):
        e=h.buffer(-k/2)
        if e.is_empty or len(shapely.get_parts(e))>1: break
        w=k
    return w
W=sorted((round(width(h),2),np.round(h.centroid.coords[0],1).tolist()) for h in frag)
print('slit passable widths (smallest)',W[:8])
P=sorted([(round(a.distance(b),2),np.round(a.centroid.coords[0],0).tolist(),np.round(b.centroid.coords[0],0).tolist()) for i,a in enumerate(frag) for b in frag[:i]],key=lambda q:q[0])[:6]
print('webs',*P,sep='\n  ');print('hole-edge',round(77.5-max(np.hypot(*np.array(h.exterior.coords).T).max() for h in frag),2),'hole-centrehole',round(min(h.distance(Point(0,0)) for h in frag)-.76,2))
for w in (.4,.5,.6): print('text lost if strokes need',w,round(100*(1-t2.buffer(-w/2).buffer(w/2).area/t2.area),1),'%')

