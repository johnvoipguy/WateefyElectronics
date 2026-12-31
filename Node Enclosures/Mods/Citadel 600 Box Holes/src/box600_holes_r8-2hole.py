# rev r8-2hole 2026-12-22: 26 holes at z59/22, all horizontal nut gaps equal ~1.7 (assumed nuts 34/22)
import sys, math
from build123d import *
src,out=sys.argv[1],sys.argv[2]
b=import_step(src); sols=sorted(b.solids(),key=lambda s:-s.volume); box=sols[0]; rest=sols[1:]
def xcyl(r,y,z,x0=266.0,x1=269.0): return Cylinder(r,x1-x0,rotation=(0,90,0)).moved(Location(((x0+x1)/2,y,z)))
v0=box.volume
old=[(11.25,-30.0,57.8),(8.7,-142.4,58.8)]+[(6.0,y,z) for y in (-52.3,-74.8,-97.8,-120.3) for z in (45.6,72.6)]
for r,y,z in old: box=box+xcyl(r+0.01,y,z)
v1=box.volume; exp=sum(math.pi*r*r*3 for r,_,_ in old)
# new layout, x = mm from right corner seen from outside (Y=-x)
BIGS=[(31.7,59.0),(31.7,22.0)]; PG=[(x,z) for x in (58.8,82.5,106.2,129.9) for z in (71.0,44.0)]; PWR=(149.3,57.5)
new=[(13.0,)+b_ for b_ in BIGS]+[(6.5,)+p for p in PG]+[(8.7,)+PWR]
for r,x,z in new: box=box-xcyl(r,-x,z,264,271)
v2=box.volume; exp2=sum(math.pi*r*r*3 for r,_,_ in new)
print('fill',round(v1-v0,1),'exp',round(exp,1),'cut',round(v1-v2,1),'exp',round(exp2,1))
box=box.clean(); export_step(Compound([box]+rest),out+'.step'); export_stl(Compound([box]+rest),out+'.stl',tolerance=0.01,angular_tolerance=0.1)
