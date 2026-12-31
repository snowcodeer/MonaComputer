from trim import *
def check(n,a,b,tol=1e-5):
 hit=a^b
 if hit.volume()>tol:print(n,round(hit.volume(),6),hit.bounding_box());raise ValueError(n)
def swept(points,r):
 import trimesh as tm
 pts=np.array(points);d=np.gradient(pts,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];vec=np.array([0,0,1]);verts=[];faces=[];N=20
 for i,(p,axis) in enumerate(zip(pts,d)):
  u=np.cross(axis,vec);u/=np.linalg.norm(u);vec=np.cross(u,axis)
  for j in range(N):
   v=j*np.pi*2/N;verts.append(p+r*(vec*np.cos(v)+u*np.sin(v)))
   if i:
    k=(i-1)*N+j;q=(i-1)*N+(j+1)%N;faces.extend([[k,q,q+N],[q+N,k+N,k]])
 for j in range(1,N-1):
  f=[0,j+1,j];faces.extend([f,[len(verts)-1-i for i in f]])
 m=tm.Trimesh(verts,faces);m.fix_normals();assert m.is_volume;return M(m)
for key,r in [('power',2.5),('data',1.5)]:
 cable=swept(json.load(open('source/leads.json'))[key],r)
 for n,s in [('base',A),('deck',B),('bolt',S),('head',H)]:check(key+n,s,cable)
print('both cable sweeps clear')
check('screw base',A,S);check('screw deck',B,S);check('insert deck',B,I);check('driver',B,pin(3.2,39.31,110))
check('seat clearance',H,pin(2.8,39.3,43.1))
check('shaft',I,S)
check('housing base',A,H)
check('neck fit',B,H,.01)
for i in range(21):
 check('drive screw',B,S.translate((0,0,i*.75)))
 check('drive base',A,S.translate((0,0,i*.75)))
cover=pin(3.35,42.3,51)
area=(cover^H).project().area()
print('roof projection',area,'of',cover.project().area())
assert area/cover.project().area()>.9999
print('top entry, M3 x 8, driver clearance, 0.8 mm head margin, covered recess OK')
check('display gap',front(F.translate((0,0,-.449))),L)
plug=box(-43.9,1.3,-7.85,8.4,16,22.3)
for d in [0,.13,.26,.39,.52]:
 obj=frame(d)
 check("seated housing",obj,shell,.0001)
 check("screen plug",obj,plug)
 check("screen",front(obj),L)
for i in range(61):
 gap=i*.25
 travel=min(.52,max(0,(13.35-gap)*.45)) if i else 0
 obj=frame(travel).translate((0,0,gap))
 check("insertion "+str(gap),obj,shell,.0001)
 check("plug",obj,plug)
 check("glass",front(obj),L)
for side,y,width in locations:
 tool=box(side*46.05,y,-36.05,1.1,2.8,59.5)
 check('release path housing',tool,shell)
 check('release path LCD plug',tool,plug)
 check('release path LCD',front(tool),L)
 assert (arm(side,y,width).translate((0,0,1))^shell).volume()>.1
print("61 approach positions checked with imposed deflection. All four catches engage. Rear access checked on open shell.")
k=world(M(t.load('source/K1-fit-only.stl')).translate((-30,3,-6.6)))
inside=B+world(box(4.5,36.46,-15.1,51,21,5))+world(box(38,40.46,-15.4,14,19,7))+world(box(-39.9,30.525,-12,22,30,1.6))+k
poses=[(16,4,9-i*.5) for i in range(18)]+[(16,4-i*.1,.64) for i in range(28)]+[(i*.25,i*.25*.075,i*.25*.04) for i in range(64,-1,-1)]
for i,(ang,y,z) in enumerate(poses):
 check('pose '+str(i),A,inside.translate((0,0,-24)).rotate((ang,0,0)).translate((0,y,24+z)))
print('passed',len(poses),'poses')
