from pathlib import Path
import numpy as np,pandas as pd,pyogrio as io,shapely as s
from geometry import limits
out=next(d for d in Path('data/processed').iterdir() if d.is_dir())
checks=[]
for i in range(0,2471398,25000):
 f=out/f'{i}.csv'
 if not f.exists():break
 r=pd.read_csv(f)
 if i%250000 and not r.category.eq('strict').any():continue
 q=r[r.corners.eq(4)].groupby('category').head(3)
 g=io.read_dataframe('data/raw/parcels.gpkg',columns=['id'],fids=q.index.values+i+1).set_index('id').to_crs(2193)
 for row in q.itertuples():
    p=s.get_coordinates(g.loc[row.id].geometry)[:-1]
    if len(p)!=4:continue
    sides=np.linalg.norm(p-np.roll(p,1,axis=0),axis=1)
    a=np.roll(sides,-1)
    diagonal=np.linalg.norm(np.roll(p,1,axis=0)-np.roll(p,-1,axis=0),axis=1)
    angle=np.degrees(np.arccos(np.clip((sides**2+a**2-diagonal**2)/(2*sides*a),-1,1)))
    if not s.Polygon(p).equals(s.Polygon(p).convex_hull):continue
    dev=max(abs(angle-90))
    assert abs(dev-row.deviation)<1e-6 and abs(np.ptp(sides)-row.range_m)<1e-7
    for k,(l,d) in limits.items():
        assert ((np.ptp(sides) if k=='strict' else 100*np.ptp(sides)/sides.mean())<=l and dev<=d)==getattr(row,k)
    checks.append((row.id,row.category,dev,np.ptp(sides)))
v=pd.DataFrame(checks,columns=['id','category','cosine_deviation','side_range'])
print(v.category.value_counts())
v.to_csv('validation/independent.csv',index=False)

