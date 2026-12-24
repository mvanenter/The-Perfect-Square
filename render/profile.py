from pypdf import PdfWriter
from pypdf.generic import NameObject as N,ArrayObject,DecodedStreamObject,NumberObject
from PIL import ImageCms
from pathlib import Path
import shutil
import sys
for file in Path('print').glob(sys.argv[1] if len(sys.argv)>1 else '*.pdf'):
 raw=Path('temp')/('source_'+file.name)
 assert not raw.exists()
 shutil.copyfile(file,raw)
 w=PdfWriter(clone_from=str(raw))
 icc=DecodedStreamObject()
 icc.set_data(ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
 icc[N('/N')]=NumberObject(3)
 icc[N('/Alternate')]=N('/DeviceRGB')
 cs=w._add_object(ArrayObject([N('/ICCBased'),w._add_object(icc)]))
 for o in list(w._objects):
    if not isinstance(o,dict):continue
    if '/ColorSpace' in o:
        a=o['/ColorSpace']
        if a=='/DeviceRGB':o[N('/ColorSpace')]=cs
        elif isinstance(a,dict):
            for k in list(a):
                if a[k]=='/DeviceRGB':a[k]=cs
    if '/Group' in o and isinstance(o['/Group'],dict) and o['/Group'].get('/CS')=='/DeviceRGB':o['/Group'][N('/CS')]=cs
 w.write(file)

