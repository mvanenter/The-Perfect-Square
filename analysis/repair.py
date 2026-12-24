import geopandas as gp,shapely as s,numpy as np,pandas as pd
from pathlib import Path
import time
raw=Path('data/raw')
coast=gp.read_file('/vsizip/'+(raw/'coast.zip').resolve().as_posix()).to_crs(2193)
land=sorted(s.get_parts(s.polygonize(s.get_parts(s.union_all(coast.geometry.values,grid_size=1)))),key=lambda x:-x.area)[:2]
#gp.GeoDataFrame({'island':['South','North']},geometry=land,crs=2193).to_file('analysis/island.gpkg')
out=next(p for p in Path('data/processed').iterdir() if p.is_dir())
for key in ['ta','urban']:
    if key=='island':b=gp.read_file('analysis/island.gpkg')
    else:b=pd.concat([gp.read_file(f) for f in sorted(raw.glob(key+'*.geojson'))],ignore_index=True)
    print(key,len(b),b.crs,b.geometry.is_valid.sum(),flush=True)
    assert b.crs.to_epsg()==2193
    labels=b.iloc[:,0].to_numpy()
    geom=b.geometry.make_valid(method='structure').values
    s.prepare(geom)
    for i in range(0,2471398,100000):
        dst=Path(f'analysis/fixed{key}{i}.csv')
        if dst.exists():continue
        files=[out/f'{j}.csv' for j in range(i,min(i+100000,2471398),25000)]
        while not files[-1].exists():time.sleep(3)
        a=pd.concat([pd.read_csv(f,usecols=['id','east','north']) for f in files],ignore_index=True)
        pts=s.points(a.east,a.north)
        tree=s.STRtree(pts)
        result=np.full(len(a),'Other or offshore' if key=='island' else 'Unassigned',object)
        for l,g in sorted(zip(labels,geom),key=lambda z:str(z[0]),reverse=True):
            result[tree.query(g,predicate='intersects')]=l
        pd.DataFrame({'id':a.id,key:result}).to_csv(dst,index=False)
    del geom,b

