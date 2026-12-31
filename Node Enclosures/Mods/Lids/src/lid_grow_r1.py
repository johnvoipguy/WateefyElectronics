# rev r1 2026-12-19: grow r4 lid walls by E mm (split at z=6 in prismatic wall zone)
import sys
from build123d import *
src,out,E=sys.argv[1],sys.argv[2],float(sys.argv[3])
s=import_step(src); ZC=6.0
pl=Plane.XY.offset(ZC)
bot=s.split(pl,keep=Keep.BOTTOM); top=s.split(pl,keep=Keep.TOP)
secs=[f for f in bot.faces() if abs(f.center().Z-ZC)<1e-3]
mid=[extrude(f,amount=E,dir=(0,0,1)) for f in secs]
r=Part()+bot
for m in mid: r=r+m
r=r+top.moved(Location((0,0,E)))
r=r.clean()
print(len(r.solids()), r.bounding_box().min, r.bounding_box().max, r.volume, s.volume)
export_step(r,out+'.step'); export_stl(r,out+'.stl',tolerance=0.01,angular_tolerance=0.1)
