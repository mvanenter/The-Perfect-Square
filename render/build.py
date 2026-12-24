from pathlib import Path
import os,pyproj
os.environ['PROJ_DATA']=os.environ['PROJ_LIB']=pyproj.datadir.get_data_dir()
import rasterio as rio, numpy as np, pandas as pd,geopandas as gp,shapely as s,pyogrio as io,json
from PIL import Image
out=Path('concept/assets')
a=pd.read_csv('output/strict.csv')
g=gp.read_file('artwork/assets/strict.gpkg').set_index('id')
pts=g.representative_point()
b=[]
for i,p in pts.items():
 d=3600 if i in [3698061,3694995] else 6800
 b.append(s.box(p.x-d,p.y-d,p.x+d,p.y+d))
gp.GeoDataFrame({'id':g.index},geometry=b,crs=2193).to_file(out/'marks.gpkg',layer='marks')
f=next(Path('data/processed').glob('*/0.csv'))
q=pd.read_csv(f)
sq=a.iloc[np.minimum(a.orientation,90-a.orientation).argmin()]
near=pd.read_csv('output/squares.csv').query('id==4973543').iloc[0]
r=q.query('category=="rectangle" and 1.85<aspect<2.3 and deviation<0.1')
r=r.loc[np.minimum(r.orientation,90-r.orientation).idxmin()]
u=q.query('category=="other" and 20<deviation<40 and 1.12<aspect<1.6 and fullness>.72 and fullness<.88')
u=u.loc[np.minimum(u.orientation,90-u.orientation).idxmin()]
data=[]
for row in [sq,near,r,u]:
 i=int(row.id)
 if row.category=='strict':p=g.loc[i].geometry
 elif row.category=='near':p=io.read_dataframe('data/processed/qualifying.gpkg',where=f'id={i}').geometry.iloc[0]
 else:p=io.read_dataframe('data/raw/parcels.gpkg',columns=['id'],fids=[row.name+1]).to_crs(2193).geometry.iloc[0]
 xy=s.get_coordinates(p)[:-1]
 assert len(xy)==4 and np.isclose(s.area(p),row.area)
 xy[:,1]*=-1
 xy-=xy.min(axis=0)
 print(i,row.category,row.variation_pct,row.deviation,xy.round(1).tolist(),flush=True)
 data.append(dict(id=i,category=row.category,variation=row.variation_pct,error=row.deviation,xy=xy.tolist()))
(out/'figures.json').write_text(json.dumps(data))
m=Image.open('artwork/temp/fabric.png')
c=Image.open('artwork/temp/coast.png')
m=m.point(lambda t: min(255,255*(t/160)**.66))
img=Image.composite(Image.new('RGB',m.size,'#324e32'),Image.new('RGB',m.size,'#f3efe3'),m)
img=Image.composite(Image.new('RGB',m.size,'#263e28'),img,c)
with rio.open(out/'fabric.tif','w',driver='GTiff',width=m.width,height=m.height,count=3,dtype='uint8',crs='EPSG:2193',transform=rio.transform.from_bounds(1020000,4690000,2140000,6270000,*m.size),compress='deflate',photometric='RGB') as dst:
 dst.write(np.asarray(img).transpose(2,0,1))
