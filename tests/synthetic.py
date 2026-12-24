from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
from geometry import *
from shapely.affinity import rotate,translate
from math import sin,cos,radians
b=s.box(0,0,10,10)
assert measure(b)['binary_exact']
for size in [.1,10,10000]:
 for x in [-1500000,0,1500000]:
    for a in [0,31,90,137]:
        assert measure(translate(rotate(s.box(0,0,size,size),a),x,5e6))['strict']
assert measure(s.Polygon([(0,0),(0,0),(5,0),(10,0),(10,10),(0,10)]))['binary_exact']
assert measure(s.box(0,0,100,1))['category']=='rectangle'
for g in [b-s.box(2,2,3,3),s.MultiPolygon([b,translate(b,20)]),s.Polygon([(0,0),(1,1),(0,1),(1,0)]),s.Polygon([(0,0),(1,0),(2,0)])]:
 assert measure(g)['category']=='excluded'
for p in [[(0,0),(5,0),(8,4),(3,4)],[(0,0),(5,0),(4,4),(0,4)],[(0,0),(5,0),(1,1),(0,5)],[(0,0),(5,.00000001),(10,0),(10,10),(0,10)]]:
 assert measure(s.Polygon(p))['category']=='other'
for k,(l,a) in limits.items():
 for f in [.999999,1.000001]:
    d=l*f if k=='strict' else 20*l*f/(200-l*f)
    assert measure(s.box(0,0,10,10+d))[k]==(f<1)
    x,y=sin(radians(a*f)),cos(radians(a*f))
    assert measure(s.Polygon([(0,0),(1,0),(1+x,y),(x,y)]))[k]==(f<1)
print('PASS synthetic geometry and 16 threshold checks')
