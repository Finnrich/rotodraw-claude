import sys,numpy as np
from svgelements import SVG,Rect,Matrix
for e in SVG.parse(sys.argv[1],reify=False).elements():
    if isinstance(e,Rect):
        x,y,w,h=map(float,(e.x,e.y,e.width,e.height)); p=np.array([tuple(e.transform.point_in_matrix_space(q)) for q in [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]])
        c=p.mean(0)-1000; print(round(np.hypot(*c)),round(np.degrees(np.arctan2(c[0],-c[1]))%360,2),np.linalg.norm(p[1]-p[0]).round(1),np.linalg.norm(p[2]-p[1]).round(1))
