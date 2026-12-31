"""Run from N12 with the same Python environment as N12's build.py."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from trim import *
out=Path(__file__).resolve().parent
# u,v in the side wall plane (u toward rear), w outward, zero on flat part.
def side(o):return o.rotate((0,-90,0)).translate((-33,5.75,-52))
def back(o):return o.translate((33,-5.75,52)).rotate((0,90,0))
def brick(x,y,z,w,d,h):return box(x,y,(z+h)/2,w,d,h-z)
def rr(w,d,r):
 return md.CrossSection.square((w-2*r,d-2*r),True).offset(r,quality=48)
def slab(w,d,r,a,b):return rr(w,d,r).extrude(b-a).translate((0,0,a))
def poly(points):
 p=np.array(points,dtype=float);return md.CrossSection([p if sum(np.linalg.det([a,b]) for a,b in zip(p,np.roll(p,-1,axis=0)))>0 else p[::-1]])
def yz(points,u,width):return poly(points).extrude(width).rotate((90,0,90)).translate((u-width/2,0,0))
def xz(points,v,length):return poly(points).extrude(length).rotate((90,0,0)).translate((0,v+length/2,0))
wall=side(shell)
# A recessed finger pocket in the housing. Edge of cover overhangs the pocket.
scoop=slab(12,8,3.8,-1.32,3).translate((0,-32.8,0))
wall-=scoop
# rounded face with a 0.5 mm 45-degree edge break. Inside clears USB plug at w=1.5.
def bevel(w,d,r,z,ch):
 return md.Manifold.hull_points([(x,y,a) for a,b in [(z,0),(z+ch,ch)] for x,y in rr(w-2*b,d-2*b,r-b).to_polygons()[0]])
blank=slab(25.6,63.6,2.5,.08,3.01)+bevel(25.6,63.6,2.5,3,0.5)
blank-=slab(23.1,60.95,1.55,-1,2.1)
# Pocket under nail lip. Outer face remains unbroken.
blank-=slab(10,7,3,-1,2.08).translate((0,-32,0))
# follow upper shoulder curve with skirt
lip=slab(25.6,63.6,2.5,-1.1,.14)-slab(23.1,60.95,1.55,-2,1)
lip=lip^yz([(24,.2),(24,.075),(27,.07),(29,.05),(32,-.08),(32,.2)],0,30)
blank+=lip
for j in range(-5,6):
 blank-=slab(15.2,1.65,.82,1.8,4).translate((0,4*j+1.5,0))
# top toes, sloped entrance. Shape in v,w. Inner top wall is at w=-3.0 to -3.4.
for u in [-8.85,6]:
 blank+=yz([(27.7,2.28),(29.09,2.28),(29.09,-2.95),(30.86,-4.72),(30.86,-5.05),(27.7,-5.05)],u,2.9 if u<0 else 4.6)
# two independent side springs at lower end, bowed inward during insertion
def spring(flex=0,nose=.36):
 def off(y):
  t=max(0,1-abs(y+14.8)/12.8)
  return flex*t*t*(3-2*t)
 def bend(x,y):return (x-off(y),y)
 top=np.linspace(-28.2,-1.4,69)
 points=[bend(10.58,y) for y in top]+[bend(9.38,y) for y in top[::-1]]
 beam=poly(points).extrude(5.1).translate((0,0,-4.2))
 # Double-ended flexures print as bridges, two roots per side.
 root=md.Manifold()
 for y in (-27.9,-1.7):
  root+=slab(1.96,3.08,.68,-4.2,2.35).translate((9.77,y,0))
 # snap under the inner face. Both bevels cam inward; pull on notch to release.
 hook=xz([(10.2,-4.18),(10.58,-4.18),(11+nose,-3.36),(11+nose,-3.13),(10.58,-2.27),(10.2,-2.27)],-14.8,3.6).translate((-flex,0,0))
 return beam+root+hook
def door(flex=0,nose=.36):
 s=spring(flex,nose)
 return blank+s+s.mirror((1,0,0))
cap=door()
frame=wall^brick(0,-.6,-5.9,32,68,1)
def check(n,o):
 print(n,o.status(),round(o.volume(),2),np.round(o.bounding_box(),2),len(o.decompose()))
def pose(o,ang,dy=0,dw=0):
 return o.translate((0,-29,0)).rotate((-ang,0,0)).translate((0,29+dy,dw))
if __name__=='__main__':
 for n,o in [('frame',frame),('door',cap),('main',wall),('seated',cap^wall)]:check(n,o)
 for a in [0,1,2,3,4,5,8,12,16,20]:
  h=pose(door(.54),a)^wall
  if h.volume()>.00001:check(a,h)
