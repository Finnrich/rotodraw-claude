import pickle,sys,shapely
from shapely.geometry import Point
S=sys.argv[1]; body,N,V,t2=pickle.load(open(S+'/v3geo.pkl','rb'))
def sc(g):
    o=[]
    for p in shapely.get_parts(g):
        if p.geom_type!='Polygon' or p.area<1e-4: continue
        rs=[p.exterior,*p.interiors]; pts=[];paths=[];i=0
        for r in rs:
            c=[[round(a,3),round(b,3)] for a,b in r.coords[:-1]]; pts+=c; paths.append(list(range(i,i+len(c)))); i+=len(c)
        o.append('polygon(points=%s,paths=%s);'%(pts,paths))
    return ''.join(o)
cols=['#2a6e3f','#3f8a55','#58a56d','#78bf88','#9bd6a6','#c4ecc9']
s=''
for k in range(6):
    lay=body.difference(N.buffer(.4+.2*k,quad_segs=8)) if k<5 else None
    reg=body if k==0 else body.difference(N.buffer(.4+.2*(k-1),quad_segs=8))
    s+='color("%s")translate([0,0,%d])linear_extrude(1){%s}\n'%(cols[0] if k==0 else cols[k],k,sc(reg))
s+='color("white")translate([0,0,7])linear_extrude(1){%s}\n'%sc(t2)
open(S+'/build/v3map.scad','w').write(s)
