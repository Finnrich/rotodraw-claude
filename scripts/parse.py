import sys, math, pickle
from svgelements import SVG, Path, Move, Close
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
import numpy as np

def subpolys(fn, step=1.0):
    svg = SVG.parse(fn, reify=True)
    polys=[]
    for e in svg.elements():
        if isinstance(e, Path):
            for sp in e.as_subpaths():
                sp=Path(sp)
                L=sp.length(error=1e-3)
                n=max(16,int(L/step))
                pts=[sp.point(t) for t in np.linspace(0,1,n,endpoint=False)]
                p=Polygon([(q.x,q.y) for q in pts]).buffer(0)
                polys.append(p)
    return polys

def evenodd(polys):
    g=Polygon()
    for p in polys: g=g.symmetric_difference(p)
    return g

disc=subpolys(sys.argv[1]); top=subpolys(sys.argv[2],0.5)
pickle.dump((disc,top),open(sys.argv[3],'wb'))
print(len(disc),len(top))
