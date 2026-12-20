import trimesh,numpy as np,sys,shapely
from shapely.geometry import Point
import manifold3d as M
m=trimesh.load(sys.argv[1],process=False); T=m.triangles.astype(float)-[84.6684,84.65053,-2]
def cap(z):
    q=T[(abs(T[:,:,2]-z)<1e-3).all(1)][:,:,:2]
    P=shapely.polygons(q); P=P[shapely.area(P)>1e-9]
    g=shapely.union_all(shapely.set_precision(P,1e-4),grid_size=1e-4)
    parts=[p for p in map(shapely.geometry.polygon.orient,[q for q in shapely.get_parts(g) if q.geom_type=="Polygon"]) if p.area>1e-3]
    out=[]
    for p in parts:
        tiny=[r for r in p.interiors if shapely.Polygon(r).area<=1e-2]
        for r in tiny: print('tiny hole',z,shapely.Polygon(r).area,r.centroid)
        out.append(shapely.Polygon(p.exterior,[r for r in p.interiors if shapely.Polygon(r).area>1e-2]))
    print('z',z,'raw area',shapely.area(P).sum(),'union',g.area,'parts',len(out),'holes',sum(len(p.interiors) for p in out))
    return shapely.simplify(shapely.union_all(out),0.002)
d=cap(0); t=cap(2.6)
print("spot",d.interiors[0].is_valid) if 0 else None; print('digits outside disc mm2',t.difference(d).area); t2=t.intersection(d)
def ext(g,h,z):
    cs=M.CrossSection([np.array(r.coords)[:-1] for p in map(shapely.geometry.polygon.orient,[q for q in shapely.get_parts(g) if q.geom_type=="Polygon"]) if p.geom_type=='Polygon' for r in [p.exterior,*p.interiors]])
    return M.Manifold.extrude(cs,h).translate((0,0,z))
x=(ext(d,2,0)+ext(t2,.7,1.9)).simplify(0.001); o=x.to_mesh()
r=trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False); r.export(sys.argv[2])
s=trimesh.load(sys.argv[2])
E=s.edges_sorted; _,c=np.unique(E,axis=0,return_counts=True)
print('status',x.status(),'genus',x.genus(),'pieces',len(x.decompose()),'| reload watertight',s.is_watertight,'winding',s.is_winding_consistent,'edge counts',np.unique(c),'tris',len(s.faces),'vol',round(s.volume,1),s.bounds.round(3).tolist())
h=[p for q in shapely.get_parts(d) for p in q.interiors]
a=min(h,key=lambda r:r.distance(Point(-48.75,15.8))); print('spot lies at hole, area',shapely.Polygon(a).area,'bounds',a.bounds,'dist',a.distance(Point(-48.75,15.8)))
print('pin hole',min((np.sqrt(4*shapely.Polygon(r).area/np.pi) for r in h)))
