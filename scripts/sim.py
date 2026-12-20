import pickle,sys,numpy as np,shapely
from shapely import affinity
from shapely.geometry import Point
S=sys.argv[1]; holes,_=pickle.load(open(S+'/m2.pkl','rb'))
L={1:(960,765),2:(1163,948),3:(1300,538),4:(903,937),5:(888,1193),6:(1015,1077),7:(1218,1197),8:(1122,1093),9:(648,945),10:(800,990),11:(942,1355),12:(693,1158),13:(423,826),14:(705,1347),15:(291,940),16:(540,1078),17:(572,1243),18:(324,1076),19:(481,668),20:(695,449),21:(684,745),22:(610,275),23:(820,613),24:(309,486),25:(772,237),26:(1078,497),27:(1088,661),28:(1181,372),29:(923,317),30:(1211,636),31:(1276,782),32:(1429,800),33:(1062,866)}
A=sorted([126.15,158.21,345.86,222.96,198.87,351.75,101.93,231.76,27.46,254.49,57.04,10.44,237.64,142.86,298.69,206.45,175.48,39.78,337.59,284.07,315.51,69.04,137.5,113.96,20.25,150.45,183.69,323.97,166.27,79.04,331.63,214.24,0])
k=77.5/742; P={n:Point((x-800)*k,(800-y)*k) for n,(x,y) in L.items()}
cnt={}
out={1:[],-1:[]}
for h in holes:
    x,y=h.centroid.x/k+800,800-h.centroid.y/k
    if 890<x<1025 and 650<y<820: n=1
    elif 560<x<685 and 675<y<835: n=21
    else: n=min(P,key=lambda n:h.distance(P[n]))
    cnt.setdefault(n,[]).append((round(x),round(y)))
    for d in out: out[d].append(affinity.rotate(h,d*A[n-1],origin=(0,0)))
print(len(A),'missing',[n for n in L if n not in cnt],{n:v for n,v in cnt.items() if len(v)>1})
def sc(g): return 'polygon(points=%s);'%[[round(a,3),round(b,3)] for a,b in g.exterior.coords[:-1]]
open(S+'/build/sim.scad','w').write('color("black"){'+''.join('translate([%d,0])linear_extrude(1){%s}'%(-70*d,''.join(map(sc,g))) for d,g in out.items())+'}')
