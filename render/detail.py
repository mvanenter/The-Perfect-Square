import geopandas as gp,pyogrio as io,shapely as s,pandas as pd
from pyproj import Transformer
tr=Transformer.from_crs(2193,4167,always_xy=True)
for row in pd.read_csv('artwork/docs/details.csv').iloc[:2].itertuples():
 x,y=row.x,row.y
 t=1250 if row.key=='north' else 38
 b=x-t,y-t,x+t,y+t
 a=io.read_dataframe('data/raw/parcels.gpkg',bbox=tr.transform_bounds(*b),columns=['id']).to_crs(2193)
 a=a[a.intersects(s.box(*b))]
 print(row.key,[sum(a.intersects(s.box(x-t*f,y-t*f,x+t*f,y+t*f))) for f in [.42,.6,.8,1]])
 a.to_file('concept/assets/'+row.key+'.gpkg',layer=row.key)
