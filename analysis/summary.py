from pathlib import Path
import pandas as pd,numpy as np,pyogrio as io,shapely as s
from geometry import limits
out=next(p for p in Path('data/processed').iterdir() if p.is_dir())
dest=Path('output')
keys=['region','ta','urban','island']
sq=[]
stats=[]
tables={k:[] for k in keys}
for i in range(0,2471398,100000):
    a=pd.concat([pd.read_csv(out/f'{j}.csv') for j in range(i,min(i+100000,2471398),25000)],ignore_index=True)
    stats.append(dict(n=len(a),invalid=(~a.valid).sum(),holes=(a.holes>0).sum(),multipart=(a.parts>1).sum(),four=a.corners.eq(4).sum(),binary_exact=a.binary_exact.eq(True).sum()))
    for key in keys:
        prefix='fixed' if key in ['ta','urban'] else ''
        b=pd.read_csv(f'analysis/{prefix}{key}{i}.csv')
        assert a.id.equals(b.id)
        a[key]=b[key]
        tables[key].append(pd.crosstab(a[key],a.category))
    sq.append(a[a.category.isin(limits)].copy())
print(pd.DataFrame(stats).sum())
pd.DataFrame(stats).sum().to_csv(dest/'audit.csv')
for k in keys:
    z=pd.concat(tables[k]).groupby(level=0).sum().astype(int)
    z['total']=z.sum(axis=1)
    z['all_square_tiers']=z[list(limits)].sum(axis=1)
    for c in [*limits,'rectangle','all_square_tiers']:z[c+'_pct']=100*z[c]/z.total
    assert z.total.sum()==2471398
    z.to_csv(dest/f'{k}.csv')
    print(k,z.nlargest(3,'strict')[['total','strict','all_square_tiers']],z.strict_pct.idxmax())
a=pd.concat(sq,ignore_index=True)
a['mean_side']=a.perimeter/4
a.to_csv(dest/'squares.csv',index=False)
a.groupby('category').area.describe().to_csv(dest/'areas.csv')
pd.crosstab(a.category,a.orientation//10*10).to_csv(dest/'orientation.csv')
e=a.groupby('category').area
a.loc[list(e.idxmin())+list(e.idxmax())].to_csv(dest/'extremes.csv',index=False)
print(a.groupby('category')[['area','mean_side']].median())
print(a[a.category=='strict'].sort_values('area').iloc[[0,-1]][['id','area','ta']])

