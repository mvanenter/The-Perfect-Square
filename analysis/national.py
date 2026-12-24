from geometry import measure,limits
import geopandas as gp,pandas as pd,pyogrio as io
from pathlib import Path
import sys,time,psutil,hashlib,json
start=time.monotonic()
src=Path(sys.argv[1])
meta=json.loads(Path('data/raw/50823-454414.json').read_bytes())
n=meta['data']['feature_count']
info=io.read_info(src)
assert info['features']==n and info['crs']=='EPSG:4167' and 'id' in info['fields']
with src.open('rb') as f:
    digest=hashlib.file_digest(f,'sha256').hexdigest()
assert digest=='76d21783128c9b6032a10632bc4db8d89119f926cf68cbda07beb245cad80e30', 'Expected archived 454414 export'
out=Path('data/processed')/digest
out.mkdir(exist_ok=True)
frames=[]
for i in range(0,n,25000):
    file=out/f'{i}.csv'
    if not file.exists():
        g=io.read_dataframe(src,columns=['id'],where=f'fid BETWEEN {i+1} AND {i+25000}').to_crs(2193)
        from batch import batch
        r=batch(g)
        r['id']=g.id.values
        pt=g.representative_point()
        r['east']=pt.x.values
        r['north']=pt.y.values
        q=g.loc[r.category.isin([*limits,'rectangle'])].copy()
        q['category']=r.category
        if len(q):q.to_file(out/f'{i}.gpkg',layer='qualifying',index=False)
        r.to_csv(file.with_suffix('.part'),index=False)
        file.with_suffix('.part').rename(file)
    frames.append(pd.read_csv(file,usecols=lambda x:x in ['id','category',*limits]))
    print(i+len(frames[-1]),n,round(time.monotonic()-start),flush=True)
a=pd.concat(frames,ignore_index=True)
assert len(a)==a.id.nunique()==n
counts=a.category.value_counts()
assert counts.sum()==n
rows=[]
union=pd.Series(False,index=a.index)
for k in limits:
    flag=a[k].eq(True)
    union=union|flag
    rows.extend([('threshold',k,flag.sum()),('cumulative',k,union.sum())])
rows.extend(('exclusive',k,counts.get(k,0)) for k in [*limits,'rectangle','other','excluded'])
z=pd.DataFrame(rows,columns=['basis','category','count'])
z['percent']=100*z['count']/n
z.to_csv(out/'national.csv',index=False)
print(z,time.monotonic()-start,getattr(psutil.Process().memory_info(),'peak_wset',None))


