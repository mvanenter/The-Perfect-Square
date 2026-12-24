from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parents[1]/'results'
a=pd.read_csv(root/'strict.csv')
assert len(a)==a.id.nunique()==20
assert a.category.eq('strict').all() and not a.binary_exact.any()
side=a[['side'+str(i) for i in range(4)]]
angle=a[['angle'+str(i) for i in range(4)]]
assert (side.max(axis=1)-side.min(axis=1)).max()<=0.001
assert (angle-90).abs().max().max()<=0.001
assert a.loc[a.area.idxmin(),'id']==3378483 and a.loc[a.area.idxmax(),'id']==7013239
assert a.island.value_counts().to_dict()=={'North':10,'South':10}
assert a.urban.str.startswith('Rural').sum()==16
n=pd.read_csv(root/'national.csv')
assert n.query('basis=="exclusive"')['count'].sum()==2471398
assert list(n.query('basis=="cumulative"')['count'])==[20,780,1642,4983]
for k in ['region','ta','urban','island']:
 b=pd.read_csv(root/(k+'.csv'))
 assert b.total.sum()==2471398 and b.strict.sum()==20
 assert b.set_index(k).strict.loc[a[k].unique()].to_dict()==a[k].value_counts().to_dict()
print('PASS national, geographic and strict parcel checks')
