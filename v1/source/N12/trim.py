from build import *
# Head coordinates. +Z points out of screen. Dimensions in mm.
def rr(w,r,z,t):
 return md.CrossSection.square((w-2*r,w-2*r),True).offset(r,quality=96).extrude(t).translate((0,-10,z))
face=(F^box(0,-10,8,100,100,3.5))-box(0,-10.375,6.25,85,85,2.5)
shell=head(H)
locations=[(1,-32,5.8),(-1,-32,5.8),(1,12,5.8),(-1,12.55,4.6)]
def arm(s,y,w,travel=0):
 # Model a bent arm as a sampled cantilever with a rigid nose
 def off(z):
  q=min(1,max(0,(5.55-z)/10))
  return travel*q*q*(3-q)/2
 def edge(x,z):return [x-off(z),z]
 zs=np.linspace(-4.45,5.55,21)
 arc=[[43.65+.7*np.cos(a),5.55+.7*np.sin(a)] for a in np.linspace(0,np.pi/2,12)]
 pts=[edge(44.35,z) for z in zs]+arc[1:]+[[43.65,6.52],[45.55,6.52]]+[edge(45.55,z) for z in zs[::-1]]+[edge(46.25,-4.45),edge(46.25,-5.35),edge(45.55,-6.95),edge(45.55,-7.5),edge(44.35,-7.5)]
 m=md.CrossSection([np.array(pts[::-1])]).extrude(w).rotate((90,0,0)).translate((0,y+w/2,0))
 return m if s==1 else m.mirror((1,0,0))
def frame(d):
 obj=face
 for loc in locations:obj+=arm(*loc,d)
 return obj
for s,y,w in locations:
 shell-=box(s*47.1,y,-5.95,3,7.1,3.5)
H=front(shell)
F=frame(0)
orange=F^rr(85.6,11.4,7.2,4)
white=F-orange
