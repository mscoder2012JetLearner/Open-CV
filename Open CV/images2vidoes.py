import cv2
import os
from PIL import Image
#image=cv2.imread(r"C:\Users\maxsc\Open CV\images\vidoe images\ghost1.jfif")
#cv2.imshow("image1",image)
#cv2.waitKey(0)
ww=0
hh=0
images=[]
vi=r"C:\Users\maxsc\Open CV\images\vidoe images"
os.chdir(vi)
for i in os.listdir("."):
    if i.endswith((".jfif",".png",".jpg","jpeg")):
        images.append(i)
print(images)
for t in images:
    oi=Image.open(os.path.join(vi,t))
    w,h=oi.size
    ww=ww+w
    hh=hh+h
numi=len(images)
mw=ww/numi
mh=hh/numi
for q in images:
    oioi=Image.open(os.path.join(vi,q))
    oioioi=oioi.resize((mw,mh),Image.Resampling.LANCZOS)
    oioioioiiooioioiahhhhhhhhhhhhhhhhhhhhhhhhhhh=oioioi.size
    print(oioioioiiooioioiahhhhhhhhhhhhhhhhhhhhhhhhhhh)
    oioioi.save(q,"PNG",quality=90)
