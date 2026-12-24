import os,pyproj
os.environ['PROJ_DATA']=os.environ['PROJ_LIB']=pyproj.datadir.get_data_dir()
from PIL import Image,ImageFilter
import rasterio as rio,numpy as np
from pathlib import Path
m=Image.open('inputs/fabric.png')
c=Image.open('inputs/coast.png')
# Keep isolated strokes crisp. Cap ink in dense centres using local coverage.
coverage=m.filter(ImageFilter.GaussianBlur(12))
strength=coverage.point(lambda x:round(240-89*min(x/145,1)))
alpha=m.point(lambda x:round(255*min(1,(x/186)**.84)))
from PIL import ImageChops
a=ImageChops.multiply(alpha,strength)
img=Image.composite(Image.new('RGB',m.size,'#344E32'),Image.new('RGB',m.size,'#F3EFE3'),a)
img=Image.composite(Image.new('RGB',m.size,'#344E32'),img,c)
canvas=Image.new('RGB',(4800,6525),'#F3EFE3')
canvas.paste(img,(300,300))
with rio.open('assets/plate.tif','w',driver='GTiff',width=canvas.width,height=canvas.height,count=3,dtype='uint8',crs='EPSG:2193',transform=rio.transform.from_bounds(940000,4610000,2220000,6350000,*canvas.size),compress='deflate',photometric='RGB') as dst:
 dst.write(np.asarray(canvas).transpose(2,0,1))

