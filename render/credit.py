from pathlib import Path
import arcpy as ar
root=Path(__file__).resolve().parents[1]
f=root/'The_Twenty_rebuilt.aprx'
p=ar.mp.ArcGISProject(str(f))
L=p.listLayouts()[0]
e=next(e for e in L.listElements('TEXT_ELEMENT') if e.text.startswith('Original NZTM'))
t=e.clone('_source')
t.text='District and city names derived from Stats NZ – Tatauranga Aotearoa, Territorial Authority 2026 (CC BY 4.0).'
t.elementPositionX=e.elementPositionX
t.elementPositionY=e.elementPositionY-7
assert not t.isOverflowing
p.save()
L.exportToPNG(str(root/'print/The_Twenty.png'),300,embed_color_profile=True)
L.exportToPDF(str(root/'print/The_Twenty.pdf'),resolution=300,image_quality='BEST',image_compression='DEFLATE',embed_fonts=True,layers_attributes='NONE',georef_info=False,embed_color_profile=True)
print(len(L.listElements('TEXT_ELEMENT')),t.text)
