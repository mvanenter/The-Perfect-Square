from stats import base,requests
import pathlib
for key,n in zip(['region','ta','urban'],['Regional_Council_2025','Territorial_Authority_2026','Urban_Rural_Areas_2026']):
 u=base+n+'/FeatureServer/0'
 fields=[f['name'] for f in requests.get(u+'?f=json').json()['fields'] if f['name'].endswith('_NAME')]
 print(key,fields,flush=True)
 for i in range(0,10000,100):
    p=pathlib.Path(f'data/raw/{key}{i}.geojson')
    if p.exists():continue
    r=requests.get(u+'/query',params=dict(where='1=1',outFields=fields[-1],outSR=2193,f='geojson',resultOffset=i,resultRecordCount=100,orderByFields='OBJECTID'),timeout=180)
    a=r.json()['features']
    if not a:break
    p.write_bytes(r.content)
    if len(a)<100:break
