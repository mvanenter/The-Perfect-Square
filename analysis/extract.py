from pathlib import Path
import zipfile,shutil,pyogrio as io,sqlite3
p=Path('data/raw/parcels.gpkg')
with zipfile.ZipFile('data/raw/50823.zip') as z:
 print(z.namelist()[:6],flush=True)
 with z.open(next(x for x in z.namelist() if x.endswith('.gpkg'))) as a,p.open('xb') as b:shutil.copyfileobj(a,b,2**20)
m=io.read_info(p)
print([m[k] for k in ('features','crs','geometry_type','fid_column','fields')])
c=sqlite3.connect('file:data/raw/parcels.gpkg?mode=ro',uri=True)
print(c.execute('select * from gpkg_geometry_columns').fetchall())
print(io.read_dataframe(p,columns=['id'],max_features=1).geometry.iloc[0].wkt[:130])
