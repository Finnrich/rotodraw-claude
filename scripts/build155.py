import pickle, math, sys, os
from shapely.geometry import Point, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
disc,top=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]
D=155.0; R=D/2; s=D/(2*916.6)
def tf(g): return affinity.scale(affinity.translate(g,-1000,-1000), s, -s, origin=(0,0))
HOLE_D=1.5; T=2.0; TXT=0.6
NOTCH_R=1.6; NOTCH_OFF=0.4
holes=tf(unary_union(disc[2:]))
txt=Polygon()
for p in top: txt=txt.symmetric_difference(p)
txt=tf(txt)
ticks=[p for p in unary_union(top).geoms if 890<Point(1000,1000).distance(p.centroid)<905]
angs=sorted((math.degrees(math.atan2(p.centroid.x-1000,-(p.centroid.y-1000))))%360 for p in ticks)
circle=Point(0,0).buffer(R,resolution=256)
notches=unary_union([Point((R+NOTCH_OFF)*math.sin(math.radians(a)),(R+NOTCH_OFF)*math.cos(math.radians(a))).buffer(NOTCH_R,resolution=32) for a in angs])
body=circle.difference(holes).difference(Point(0,0).buffer(HOLE_D/2,resolution=64))
txt=txt.intersection(body).buffer(0)
def scad_poly(g):
    gs=list(g.geoms) if hasattr(g,'geoms') else [g]
    out=[]
    for p in gs:
        if p.is_empty or p.geom_type!='Polygon': continue
        rings=[list(p.exterior.coords)[:-1]]+[list(r.coords)[:-1] for r in p.interiors]
        pts=[];paths=[];i=0
        for r in rings:
            pts+=r; paths.append(list(range(i,i+len(r)))); i+=len(r)
        out.append('polygon(points=[%s],paths=%s);'%(','.join('[%.4f,%.4f]'%q for q in pts),paths))
    return '\n'.join(out)
open(os.path.join(out,'disc2d.scad'),'w').write('module disc2d(){\n'+scad_poly(body)+'\n}\nmodule text2d(){\n'+scad_poly(txt)+'\n}\n')
print('angles',[round(a,2) for a in angs])
print('body area',body.area,'text area',txt.area)
