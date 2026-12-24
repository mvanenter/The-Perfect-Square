import arcpy as ar,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for f in root.glob('*.aprx'):
 p=ar.mp.ArcGISProject(str(f))
 if '--clean' in sys.argv:
    p.updateDatabases([d for d in p.databases if d['isDefaultDatabase']])
    p.save()
    p=ar.mp.ArcGISProject(str(f))
 assert len(p.listLayouts())==1 and not p.listBrokenDataSources()
 for m in p.listMaps():
    for l in m.listLayers():
        if l.supports('DATASOURCE'):
            print(l.name)
            assert str(root).lower() in l.dataSource.lower()
 assert Path(p.defaultGeodatabase).is_dir()
 print(f.name,len(p.listMaps()),'maps checked')
 del p
