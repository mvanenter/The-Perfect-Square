import numpy as np,pandas as pd,pyogrio as io,shapely as s,geopandas as gp
from pathlib import Path
from pyproj import Transformer,CRS
from PIL import Image
from matplotlib.backends.backend_agg import RendererAgg
from matplotlib.path import Path as Line
from matplotlib.transforms import Affine2D
out=Path('artwork/assets')
src='data/raw/parcels.gpkg'
g=io.read_dataframe('data/processed/qualifying.gpkg',where="category='strict'").set_index('id').join(pd.read_csv('output/strict.csv').set_index('id'),rsuffix='_csv').sort_values('north',ascending=False)
assert len(g)==20
g.reset_index()[['id','geometry']].to_file(out/'strict.gpkg',layer='strict')
gp.GeoDataFrame(geometry=g.representative_point(),crs=2193).reset_index().to_file(out/'locations.gpkg',layer='locations')
tr=Transformer.from_crs(2193,4167,always_xy=True)
audit=[]
for pid,key,w,h in [(3378483,'city',32,24),(7013239,'north',950,712.5),(3698061,'west',46000,40250)]:
 r=g.loc[pid]
 x,y=r.east,r.north
 if key=='west':x,y=1445500,5265000
 bbox=(x-w/2,y-h/2,x+w/2,y+h/2)
 a=io.read_dataframe(src,bbox=tr.transform_bounds(*bbox),columns=['id']).to_crs(2193)
 a=a[a.intersects(s.box(*bbox))]
 a.to_file(out/(key+'.gpkg'),layer=key,index=False)
 p=a[a.id==pid].geometry.iloc[0]
 ls=np.linalg.norm(np.diff(s.get_coordinates(p),axis=0),axis=1)
 assert np.allclose(ls,[r['side'+str(i)] for i in range(4)],rtol=0,atol=1e-8)
 audit.append([key,pid,x,y,w,h,len(a),p.area,*ls,ls.mean()])
 print(audit[-1],flush=True)
pd.DataFrame(audit,columns='key id x y width height features area a b c d mean'.split()).to_csv('artwork/docs/details.csv',index=False)
W,H=4200,5925
def draw(renderer,geometry,thick):
 lines=s.get_parts(s.boundary(geometry))
 xy,idx=s.get_coordinates(lines,return_index=True)
 codes=np.ones(len(xy),dtype='uint8')*2
 codes[0]=1
 codes[1:][idx[1:]!=idx[:-1]]=1
 path=Line(xy,codes)
 path.should_simplify=False
 gc=renderer.new_gc()
 gc.set_linewidth(thick)
 renderer.draw_path(gc,path,Affine2D().translate(-1020000,-4690000).scale(W/1120000))
def mask(r):return Image.fromarray(np.asarray(r.buffer_rgba())[:,:,3].copy())
r=RendererAgg(W,H,72)
for i in range(0,2471398,40000):
 a=io.read_dataframe(src,columns=[],where=f'fid between {i+1} and {i+40000}').to_crs(2193)
 draw(r,a.geometry.values,.46)
 if i%400000==0:print(i,flush=True)
m=mask(r)
m.save('artwork/temp/fabric.png')
r=RendererAgg(W,H,72)
coast=gp.read_file('/vsizip/'+Path('data/raw/coast.zip').resolve().as_posix()).to_crs(2193)
orig=s.boundary
s.boundary=lambda g:g
draw(r,coast.geometry.values,2.0)
s.boundary=orig
mask(r).save('artwork/temp/coast.png')
