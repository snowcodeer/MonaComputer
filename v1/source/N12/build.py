from parts import *
import manifold3d as md,json
from pathlib import Path
def M(m):return md.Manifold(md.Mesh(np.asarray(m.vertices,dtype=np.float32),np.asarray(m.faces,dtype=np.uint32)))
def mesh(o):
 v=o.to_mesh();s=t.Trimesh(v.vert_properties[:,:3],v.tri_verts)
 assert s.is_volume and s.body_count==1,(o.status(),s.is_volume,s.body_count)
 return s
def box(x,y,z,w,d,u):return md.Manifold.cube((w,d,u),True).translate((x,y,z))
def pin(r,z,end):return md.Manifold.cylinder(end-z,r,r,64).translate((0,102.35,z))
def local(o):return o.translate((0,0,-27.9)).rotate((-7,0,0))
def world(o):return o.rotate((7,0,0)).translate((0,0,27.9))
def head(o):return o.translate((0,-78,-117.2)).rotate((-72,0,0))
def front(o):return o.rotate((72,0,0)).translate((0,78,117.2))
A=M(a);B=local(M(b))
for s in [-1,1]:
 for y,top in [(34,-2.2),(84.6,.3)]:
  B-=box(56*s,y,top-10,4,10.4,20)
  A-=world(box(56.8*s,y,-12,3.52,9.5,10))
for x in [-27,27]:
 B+=box(x,2.35,-3.64,12,2.6,5.6)
 B+=box(x,.88,-5.28,12,4.7,2.32)
B=max(B.decompose(),key=lambda o:o.volume())
B=world(B)
# Vertical screw, accessed before the head goes on. Seat at 39.30 mm.
B+=pin(5.05,36.4,41.6)
B-=pin(1.8,35,48)
B-=pin(3.35,39.3,55)
A+=pin(5.2,8,36.36)
A-=pin(2.05,30.1,37)
A-=pin(2.32,35.81,37)
S=pin(2.8,39.3,42.3)+pin(1.5,31.3,39.35)
S-=md.Manifold.cylinder(1.7,1.45,1.45,6).translate((0,102.35,40.7))
I=pin(2.25,31.31,36.31)-pin(1.55,31,37)
H=M(h);F=head(M(f));L=M(l)
def test(A,B):
 hit=A^B
 if hit.volume()>1e-5:print(round(hit.volume(),4),np.round(hit.bounding_box(),2))
def pose(angle,dy=0,dz=0):
 return B.translate((0,0,-24)).rotate((angle,0,0)).translate((0,dy,24+dz))
if __name__=='__main__':
 for nm,obj in [('base',A),('deck',B),('screw',S),('insert',I)]:print(nm,obj.status(),len(obj.decompose()));mesh(obj).export(nm+'.stl')
 for ang,dy,dz in [(0,0,0),(1,0,0),(3,0,0),(6,0,0),(9,0,0),(12,0,0),(15,0,0),(15,3,0),(15,3,3),(15,3,8)]:
  print(ang,dy,dz,end=' ');test(A,pose(ang,dy,dz));print()
 print('head');test(B,H);test(A,H);test(H,front(F));test(front(F),L)
