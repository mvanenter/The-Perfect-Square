import arcpy as ar,os,sys,csv
from pathlib import Path
art=Path(__file__).resolve().parents[1]
assets=art/'assets'
p=ar.mp.ArcGISProject(str(art/'The_Perfect_Square.aprx'))

draft=art/'temp'/('draft'+sys.argv[1]+'.aprx')
assert not draft.exists()
p.saveACopy(str(draft))
p=ar.mp.ArcGISProject(str(draft))
p.homeFolder=str(art)
if not (art/'Studio.gdb').exists():ar.management.CreateFileGDB(str(art),'Studio.gdb')
p.defaultGeodatabase=str(art/'Studio.gdb')
base=p.listMaps()[0]
for extra in p.listMaps()[1:]:p.deleteItem(extra)
for l in base.listLayers():base.removeLayer(l)
for old in p.listLayouts() if hasattr(p,'listLayouts') else []:p.deleteItem(old)
L=p.createLayout(420,594,'MILLIMETER','CONCEPT EDITION   /   A2')
P=ar.Point
def pt(x,y):return P(x,594-y)
def box(x,y,w,h):
 return ar.Polygon(ar.Array([pt(x,y),pt(x+w,y),pt(x+w,y+h),pt(x,y+h),pt(x,y)]))
ink='10221E'
iv='F3EFE3'
red='E64A2E'
moss='344E32'
def rgb(c):return [*bytes.fromhex(c),100]
def rect(name,x,y,w,h,c):
 e=p.createGraphicElement(L,box(x,y,w,h),None,name)
 z=e.getDefinition('V3')
 for layer in z.graphic.symbol.symbol.symbolLayers:
    if hasattr(layer,'width'):layer.width=0;layer.enable=False
    elif hasattr(layer,'color'):layer.color.values=rgb(c)
 e.setDefinition(z)
def label(name,x,y,txt,size,bold=True,c=ink):
 e=p.createTextElement(L,pt(x,y),'POINT',txt,size,'Century Gothic','Bold' if bold else 'Regular',None,name)
 e.setAnchor('TOP_LEFT_CORNER')
 e.elementPositionX=x;e.elementPositionY=594-y
 z=e.getDefinition('V3')
 z.graphic.symbol.symbol.symbol.symbolLayers[0].color.values=rgb(c)
 e.setDefinition(z)
 return e
def add(m,key,fill,edge,weight,where=''):
 path=str((assets)/(key+'.gpkg'))
 ar.env.workspace=path
 layer=m.addDataFromPath(os.path.join(path,ar.ListFeatureClasses()[0]))
 if where:layer.definitionQuery=where
 sy=layer.symbology
 sy.renderer.symbol.color={'RGB':rgb(fill) if fill else [0,0,0,0]}
 sy.renderer.symbol.outlineColor={'RGB':rgb(edge)}
 sy.renderer.symbol.outlineWidth=weight
 layer.symbology=sy
 layer.name=key.title()
 return layer
def frame(m,x,y,w,h,cx,cy,scale):
 f=L.createMapFrame(box(x,y,w,h),m,m.name)
 z=f.getDefinition('V3')
 z.graphicFrame.borderSymbol.symbol.symbolLayers[0].width=0
 f.setDefinition(z)
 f.camera.X=cx;f.camera.Y=cy;f.camera.scale=scale
 print(m.name,f.camera.getExtent(),flush=True)
 return f
rect('Ivory paper',0,0,420,594,iv)
def new(name):return p.copyItem(base,name)
m=new('01   Aotearoa')
r=m.addDataFromPath(str(assets/'plate.tif'))
z=r.getDefinition('V3')
z.colorizer.stretchType='None'
z.colorizer.useGammaStretch=False
z.colorizer.gammaR=z.colorizer.gammaG=z.colorizer.gammaB=1.0
z.colorizer.useDefaultMapping=False
z.colorizer.resamplingType='BilinearInterpolation'
r.setDefinition(z)

import math,json
add(m,'marks',red,iv,1.2)
frame(m,0,0,345,455,1545125,5470125,3450000)
def text(x,y,msg,size,b=False,c=ink,width=None,center=False):
 e=label(msg[:40],x,y,msg,size,b,c)
 if width:e.textSize=e.textSize*width/e.elementWidth
 if msg in ('SQUARE','THE PERFECT'):
    z=e.getDefinition('V3'); sym=z.graphic.symbol.symbol
    sym.haloSize=1.35; sym.haloSymbol=sym.symbol; e.setDefinition(z)
 if center:e.elementPositionX=x-e.elementWidth/2
 return e
def line(a,b,w=.34,c=ink):
 x,y=a;u,v=b
 h=math.hypot(v-y,u-x)
 dx=(y-v)*w/(2*h);dy=(u-x)*w/(2*h)
 corners=[pt(x+dx,y+dy),pt(u+dx,v+dy),pt(u-dx,v-dy),pt(x-dx,y-dy)]
 e=p.createGraphicElement(L,ar.Polygon(ar.Array(corners+[corners[0]])),None,'Construction line')
 z=e.getDefinition('V3')
 for sl in z.graphic.symbol.symbol.symbolLayers:
    if hasattr(sl,'width'):sl.enable=False;sl.width=0
    elif hasattr(sl,'color'):sl.color.values=rgb(c)
 e.setDefinition(z)
def border(x,y,w,d,c):
 for a,b,h,v in [(x,y,w,d),(x,y+w-d,w,d),(x,y,d,w),(x+w-d,y,d,w)]:rect('Frame',a,b,h,v,c)
text(10,5,'THE PERFECT',72,True,width=165)
text(10,33.5,'SQUARE',72,True,width=119)
border(136,39,23,1.9,red)
rect('Vermilion line',12,68,56,.85,red)
text(11,72,'The geometry of land in Aotearoa',24,width=165)
text(10,110,'20',116,True,red)
text(13,153,'strict computational squares',22,True)
text(13,164,'among 2,471,398 primary land parcels.',19)
text(13,178,'0.000809%   /   About 1 in 123,570',15)
meta={r['key']:r for r in csv.DictReader(open(art/'inputs/details.csv'))}
for k,x,y,w,span,bar,title,area in [('north',325,11,80,1280,250,'Far North District','25,883.126'),('city',296,275,108,55,10,'Christchurch City','11.686')]:
 d=meta[k]
 cx=float(d['x']);cy=float(d['y'])
 a,b=(cx-950000)/3450,(6255000-cy)/3450
 end=y+w*(.44 if k=='north' else .52)
 line((a+2.1,b+(end-b)*2.1/(x-a)),(x,end),.42)
 z=new(title)
 add(z,k,None,moss,.95)
 add(z,'strict',red,red,.28,'id = '+d['id'])
 frame(z,x,y,w,w,cx,cy,1000*span/w)
 border(x,y,w,.58,moss)
 text(x,y+w+3,title,19,True)
 text(x,y+w+13,('Largest' if k=='north' else 'Smallest')+'   /   '+area+' m²',15)
 bw=bar*w/span
 rect(k+' distance',x+3,y+w+26,bw,.6,ink)
 text(x+bw+5,y+w+23,str(bar)+' m',12)
 text(x+46,y+w+23,'LINZ '+d['id'],12)
text(279,429,'NZTM2000   /   1:3,450,000',15,True)
text(279,438,'Main islands and nearby islands. Marks enlarged.',13)
text(279,446,'Westland markers may overlap at reduced size.',13,True)
rect('Regional rule',279,455,125,.65,red)
text(12,449,'Four equal sides. Four right angles.',36,width=251)
figs=json.loads((assets/'figures.json').read_text())
for j,(row,cx,w,caption) in enumerate(zip(figs,[51,143,250,361],[55,60,82,66],['Square','Near-square','Rectangle','Irregular'])):
 xy=row['xy']
 f=w/max(a for a,b in xy)
 h=f*max(b for a,b in xy)
 vs=[(cx-w/2+f*a,509-h/2+f*b) for a,b in xy]
 for i,(a,b) in enumerate(zip(vs,vs[1:]+vs[:1])):
    line(a,b,.95)
    if j==3:continue
    dx,dy=b[0]-a[0],b[1]-a[1]
    l=math.hypot(dx,dy)
    nx,ny=-dy/l,dx/l
    if nx*(a[0]-cx)+ny*(a[1]-509)<0:nx,ny=-nx,-ny
    u,v=[(q[0]+nx*6,q[1]+ny*6) for q in (a,b)]
    line(u,v,.36)
    for x,y in (u,v):line((x-2*nx,y-2*ny),(x+2*nx,y+2*ny),.42)
 if j==0:
    x,y=vs[1]
    line((x,y-8),(x+8,y-8),.48)
    line((x+8,y-8),(x+8,y),.48)
 text(cx,547,caption,25,center=True)
 text(cx,560,['Strict tolerance','0.715% side spread   /   0.987° error','1.88 : 1 aspect ratio','28.776° angle error'][j],12,center=True)
rect('Footer rule',12,568,396,.65,red)
text(12,569.7,'Strict limits: 1 mm side spread and 0.001° angle error. No exact binary matches in NZTM2000.',14,True)
text(12,576.5,'Digital geometry only. Physical and legal boundaries are unverified. Drawings use independent scales.',13)
text(12,583,'Contains data sourced from the LINZ Data Service licensed for reuse under CC BY 4.0.   /   Parcels 50823 and Topo50 coastlines.',12)
text(283,583,'MELANIE VAN ENTER · CARTOGRAPHY & DESIGN',12,True,width=124)
main=L
p.save()




# Supplementary plate made from the four stored vertices of each strict polygon.
L=p.createLayout(420,594,'MILLIMETER','THE TWENTY   /   Supplement')
rect('Ivory',0,0,420,594,iv)
text(15,10,'THE TWENTY',54,True,width=182)
text(16,47,'Strict computational squares of Aotearoa',25)
text(275,47,'North to south   /   Normalised, not to scale',14,True)
rect('Hairline',16,64,388,.68,red)
with open(art/'inputs/strict.csv',encoding='utf-8-sig') as fh:rows=sorted(csv.DictReader(fh),key=lambda x:-float(x['north']))
layer=str((art/'assets/strict.gpkg').resolve())
ar.env.workspace=layer
polys={int(k):[v for v in poly.getPart(0) if v] for k,poly in ar.da.SearchCursor(os.path.join(layer,ar.ListFeatureClasses()[0]),['id','SHAPE@'])}
for i,row in enumerate(rows):
 x=65+96*(i%4);y=113+98*(i//4)
 pid=int(row['id'])
 pts=polys[pid][:4]
 mx=sum(a.X for a in pts)/4;my=sum(a.Y for a in pts)/4
 factor=45/math.sqrt(float(row['area']))
 seq=[(x+(a.X-mx)*factor,y-(a.Y-my)*factor) for a in pts]
 for a,b in zip(seq,seq[1:]+seq[:1]):line(a,b,.95,red)
 text(x,y+34,row['ta'],14,True,center=True)
 text(x,y+42,str(pid)+'   /   '+format(float(row['area']),',.3f')+' m²',12,center=True)
rect('Closing rule',16,565,388,.5,ink)
text(16,571,'Original NZTM2000 orientations. Contains data sourced from the LINZ Data Service licensed for reuse under CC BY 4.0.',12)
text(291,571,'MELANIE VAN ENTER · CARTOGRAPHY & DESIGN',12,True,width=113)
p.deleteItem(base)
p.save()


for n,plate in enumerate(['The_Perfect_Square','The_Twenty']):
 target=art/(plate+'_rebuilt.aprx')
 assert not target.exists()
 p.saveACopy(str(target))
 project=ar.mp.ArcGISProject(str(target))
 for lay in project.listLayouts():
    if lay.name.startswith('THE TWENTY') != bool(n):project.deleteItem(lay)
 if n:
    for m in project.listMaps():project.deleteItem(m)
 project.save()
 del project
 check=ar.mp.ArcGISProject(str(target))
 assert not check.listBrokenDataSources() and len(check.listLayouts())==1
 layout=check.listLayouts()[0]
 assert layout.pageWidth==420 and layout.pageHeight==594
 print(plate,'text',len(layout.listElements('TEXT_ELEMENT')),'overflows',[t.name for t in layout.listElements('TEXT_ELEMENT') if t.isOverflowing],flush=True)
 for f in layout.listElements('MAPFRAME_ELEMENT'):
    print(f.name,f.map.spatialReference.factoryCode,f.camera.scale)
 layout.exportToPNG(str(art/'print'/(plate+'.png')),300,embed_color_profile=True)
 layout.exportToPDF(str(art/'print'/(plate+'.pdf')),resolution=300,image_quality='BEST',image_compression='DEFLATE',embed_fonts=True,layers_attributes='NONE',georef_info=False,embed_color_profile=True)


