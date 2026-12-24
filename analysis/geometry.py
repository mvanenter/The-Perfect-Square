from math import hypot,atan2,degrees,dist
from fractions import Fraction
import shapely as s

limits=dict(strict=(.001,.001),extreme=(.1,.1),near=(1,1),approximate=(5,3))

def integer_points(p):
    ratios=[z.as_integer_ratio() for xy in p for z in xy]
    scale=max(d for n,d in ratios)
    it=iter(n*(scale//d) for n,d in ratios)
    return list(zip(it,it))

def edges(p):
    return [(c-a,d-b) for (a,b),(c,d) in zip(p,p[1:]+p[:1])]

def measure(g):
    parts=list(s.get_parts(g))
    r=dict(valid=bool(s.is_valid(g)),parts=len(parts),holes=sum(len(x.interiors) for x in parts),
           category='excluded',area=s.area(g),perimeter=s.length(g))
    if not r['valid'] or not r['area'] or len(parts)!=1 or r['holes']:return r
    raw=list(parts[0].exterior.coords)
    p=[a for a,b in zip(raw,raw[1:]) if a!=b]
    e=edges(integer_points(p))
    p=[z for i,z in enumerate(p) if e[i-1][0]*e[i][1]!=e[i-1][1]*e[i][0]]
    r.update(corners=len(p),category='other')
    if len(p)!=4:return r
    e=edges(integer_points(p))
    cross=[e[i-1][0]*y-e[i-1][1]*x for i,(x,y) in enumerate(e)]
    dot=[e[i-1][0]*x+e[i-1][1]*y for i,(x,y) in enumerate(e)]
    sign=1 if sum(c>0 for c in cross)>2 else -1
    angles=[180-degrees(atan2(sign*c,d)) for c,d in zip(cross,dot)]
    lengths=[hypot(x,y) for x,y in edges(p)]
    delta=max(lengths)-min(lengths)
    pct=400*delta/sum(lengths)
    dev=max(abs(a-90) for a in angles)
    ring=list(g.minimum_rotated_rectangle.exterior.coords)
    w,h=sorted(dist(a,b) for a,b in zip(ring,ring[1:3]))
    r.update(binary_exact=not any(dot) and len({x*x+y*y for x,y in e})==1,
        range_m=delta,variation_pct=pct,deviation=dev,width=w,height=h,aspect=h/w,
        fullness=g.area/(w*h),orientation=degrees(atan2(*edges(ring[:-1])[0][::-1]))%90)
    for i,(l,a) in enumerate(zip(lengths,angles)):
        r['side'+str(i)]=l
        r['angle'+str(i)]=a
    for k,(l,a) in limits.items():
        r[k]=(delta if k=='strict' else pct)<=l and dev<=a
    opp=max(200*abs(x-y)/(x+y) for x,y in zip(lengths,lengths[2:]))
    ratio=(lengths[0]+lengths[2])/(lengths[1]+lengths[3])
    rect=dev<=3 and opp<=5 and max(ratio,1/ratio)>205/195
    r['category']=next((k for k in limits if r[k]),'rectangle' if rect else 'other')
    return r
