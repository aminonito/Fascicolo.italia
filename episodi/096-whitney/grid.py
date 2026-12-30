import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","..","engine")); sys.path.insert(0,HERE)
from fi import *; from fx import *
configure(1920,1080,30)
mod=sys.argv[1]; names=sys.argv[2].split(","); out=sys.argv[3]
if mod!="none": __import__(mod)
import fx
im=Image.new("RGBA",(1600,(len(names)+7)//8*240),(40,40,46,255)); d=ImageDraw.Draw(im)
for k,n in enumerate(names):
    try:
        ic=fx.icon(n,200)
        im.alpha_composite(ic,(k%8*200,k//8*240))
    except Exception as e: print(n,e)
    d.text((k%8*200+5,k//8*240+205),n,fill=(255,255,0,255))
im.convert("RGB").save(out)
