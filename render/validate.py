from pathlib import Path
from PIL import Image
import numpy as np, pandas as pd,geopandas as gp,shapely as s,json,sys
from pypdf import PdfReader
a=pd.read_csv('inputs/strict.csv').set_index('id')
g=gp.read_file('assets/strict.gpkg').set_index('id')
b=gp.read_file('assets/marks.gpkg').set_index('id')
assert set(a.index)==set(b.index)==set(g.index) and len(g)==len(a)==len(b)==20
assert all(not x.intersects(y) for i,x in enumerate(b.geometry) for y in b.geometry.iloc[i+1:])
for i,r in a.iterrows():
 p=g.loc[i].geometry
 assert p.is_valid and p.area>0 and len(p.geoms)==1 and not p.geoms[0].interiors
 assert abs(p.area-r.area)<1e-6
 assert b.loc[i].geometry.centroid.distance(p.representative_point())<1e-6
 v=np.diff(s.get_coordinates(p),axis=0)
 assert len(v)==4
 lens=np.linalg.norm(v,axis=1)
 dots=(v*np.roll(v,1,axis=0)).sum(axis=1)
 err=np.abs(np.degrees(np.arcsin(dots/(lens*np.roll(lens,1)))))
 assert np.ptp(lens)<=.001 and err.max()<=.001
 assert abs(np.ptp(lens)-r.range_m)<1e-9 and abs(err.max()-r.deviation)<1e-9
assert a.area.idxmin()==3378483 and a.area.idxmax()==7013239
for k,i in [('city',3378483),('north',7013239)]:
 p=gp.read_file('assets/'+k+'.gpkg').set_index('id').loc[i].geometry
 assert p.equals_exact(g.loc[i].geometry,1e-8)
print('20 valid strict polygons, 20 distinct centred markers, 2 matched inset geometries. Maximum spreads',a.range_m.max(),a.deviation.max())

z=pd.read_csv('evidence/national.csv')
assert z.query('basis=="exclusive"')['count'].sum()==2471398
assert len(pd.read_csv('evidence/squares.csv'))==4983
if '--national' in sys.argv:
 d=next(Path('data/processed').glob('76d217*'))
 A=pd.concat([pd.read_csv(f,usecols=['id','category','binary_exact','range_m','deviation','corners']) for f in d.glob('[0-9]*.csv')])
 assert len(A)==A.id.nunique()==2471398 and A.binary_exact.eq(True).sum()==0
 assert set(A.loc[(A.range_m<=.001)&(A.deviation<=.001)&(A.corners==4),'id'])==set(a.index)
 assert A.category.value_counts().to_dict()==z.query('basis=="exclusive"').set_index('category')['count'].to_dict()
 for item in json.load(open('assets/figures.json')):
    row=A[A.id==item['id']].iloc[0]
    assert row.category==item['category'] and abs(row.deviation-item['error'])<1e-8
 print('Stage 1 metrics reconciled',len(A),A.category.value_counts().to_dict(),'zero projected exact matches. All figure categories confirmed.')
for f in Path('print').glob('*.pdf'):
 im=Image.open(f.with_suffix('.png'))
 assert im.size==(4961,7016) and abs(im.info['dpi'][0]-300)<.01 and 'srgb' in im.info
 reader=PdfReader(f)
 assert len(reader.pages)==1
 p=reader.pages[0]
 size=np.array([float(p.mediabox.width),float(p.mediabox.height)])*25.4/72
 assert np.allclose(size,[420,594],atol=.01)
 fonts=[];profiles=[];images=[]
 for n in range(1,reader.trailer['/Size']):
    obj=reader.get_object(n)
    if not isinstance(obj,dict):continue
    if obj.get('/Type')=='/FontDescriptor':
        assert '/FontFile2' in obj
        fonts.append(obj['/FontName'])
    if obj.get('/Subtype')=='/Image' and obj['/ColorSpace'][0]=='/ICCBased':images.append((obj['/Width'],obj['/Height']))
    if obj.get('/N')==3 and hasattr(obj,'get_data'):profiles.append(len(obj.get_data()))
 assert len(fonts)>=2 and profiles
 if 'Square' in f.name:
    import re
    painted=0
    for ref in p['/Resources']['/XObject'].values():
        form=ref.get_object()
        code=form.get_data()
        if not b'/Image_' in code:continue
        assert b'0.24 0 0 -0.24' in code
        for w,h,key in re.findall(rb'(\d+) 0 0 -(\d+) [\d.-]+ [\d.-]+ cm\s+/GSF_alpha_FFFF gs\s+0 0 1 1 re\s+W\s+n\s+(/Image_\d+) Do',code):
            tile=form['/Resources']['/XObject'][key.decode()]
            assert int(w)==tile['/Width'] and int(h)==tile['/Height']
            painted+=int(w)*int(h)
    print('Placed raster pixels at 300 dpi including reused tiles',painted)
    assert painted>=4074*5374
 txt=p.extract_text()
 if 'Twenty' in f.name:assert all(str(i) in txt for i in a.index)
 else:
    assert all(t in txt for t in ['3378483','7013239','2,471,398','Westland'])
    for x,y in zip(a.east,a.north):
        u,v=round((x-950000)/3450*300/25.4),round((6255000-y)/3450*300/25.4)
        R,G,B=im.getpixel((u,v))[:3]
        assert R>185 and G<125 and B<105
 print(f.name,size,'mm',im.size,'PNG, embedded fonts',fonts,'RGB profile bytes',profiles,'unique raster pixels',sum(int(x)*int(y) for x,y in images))

