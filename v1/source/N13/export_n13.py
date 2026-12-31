from door import *
for folder in ("CAD","Test"): (out/folder).mkdir(parents=True, exist_ok=True)
from zipfile import ZipFile,ZIP_DEFLATED
from xml.etree import ElementTree as ET
frame=max(frame.decompose(),key=lambda o:o.volume())
# Test-only feet outside the mating area. Bridge under curved top rim.
frame+=brick(0,32.85,-2.35,32,1.10,0)
for u in [-14.5,14.5]:frame+=brick(u,28,-2.15,3,9,0)
def clear(a,b):
 h=a^b
 assert h.volume()<1e-6,(h.volume(),h.bounding_box())
def printpart(o,name):
 t1=mesh(o); t1.apply_translation([-t1.bounds[:,0].mean(),-t1.bounds[:,1].mean(),-t1.bounds[0,2]])
 f=out/(name+'.stl');t1.export(f); m=t.load(f)
 assert m.is_volume and m.body_count==1 and m.is_watertight
 print(name,m.extents.round(3),round(m.volume/1000,2),'cc')
 return m
def faceDown(o):return o.rotate((180,0,0))
for ob in [wall,frame]:clear(ob,cap)
clear(front(back(wall)),front(F));clear(front(back(wall)),L)
assert (frame^cap.translate((0,0,1.5))).volume()>1
assert (wall^cap.translate((0,0,1.5))).volume()>1
assert (wall^pose(cap,2)).volume()>1
assert (wall^pose(cap,0,-.0,1.3)).bounding_box()[4]>29
print('Seated clearance and top and side engagement OK')
# Top toes enter first. Seating uses sampled elastic displacement, no load solver.
def sweep_tube(points,r):
 pts=np.array(points);d=np.gradient(pts,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];vec=np.array([0,0,1]);verts=[];faces=[];N=20
 for i,(p,axis) in enumerate(zip(pts,d)):
  u=np.cross(axis,vec);u/=np.linalg.norm(u);vec=np.cross(u,axis)
  for j in range(N):
   v=j*np.pi*2/N;verts.append(p+r*(vec*np.cos(v)+u*np.sin(v)))
   if i:
    k=(i-1)*N+j;q=(i-1)*N+(j+1)%N;faces.extend([[k,q,q+N],[q+N,k+N,k]])
 for j in range(1,N-1):
  f=[0,j+1,j];faces.extend([f,[len(verts)-1-i for i in f]])
 m=t.Trimesh(verts,faces);m.fix_normals();assert m.is_volume;return M(m)
keep=[side(head(sweep_tube(json.load(open('source/leads.json'))[key],r))) for key,r in [('data',1.65),('power',2.6)]]
for spec in [(-3,-.35,-4,8,19.4,11),(-3,-12.75,-4,6,5.8,6),(-3,19.75,-4.45,7.5,13.2,9.6), (0,.75,-11.8,19,53,5.2)]:
 keep.append(box(*spec))
path=[(8,-2.55,6-i*.25,0) for i in range(22)]+[(8,-2.55*j,.55*j,0) for j in np.linspace(1,0,21)]+[(a,0,0,np.interp(a,[0,.17,.68,4.48,5.18,8],[0,0,.48,.48,0,0])) for a in np.linspace(8,0,81)]
for a,dy,dw,flex in path:
 d=pose(door(flex) if flex else cap,a,dy,dw)
 try:
  clear(wall,d);clear(frame,d)
  for o in keep:clear(o,d)
 except AssertionError as e:print('pose',a,dy,dw,flex);raise
print(len(path),'poses passed including connector envelopes and modelled power and keyboard cables')
housing=back(wall).rotate((180,0,0)).translate((0,0,9.3))
m=mesh(housing);f=out/'CAD/04 N13 side-port housing.stl';m.export(f);assert t.load(f).is_volume
a=printpart(faceDown(cap),'CAD/05 N13 vent cover')
b=printpart(faceDown(frame),'Test/Socket strip')
# Standard 3MF in millimetres, two independent objects, assembled on one plate.
model=ET.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
res=ET.SubElement(model,'resources');build=ET.SubElement(model,'build')
for i,(m,x,name) in enumerate([(a,108,'05 Vent cover'),(b,148,'Test socket')],1):
 o=ET.SubElement(res,'object',id=str(i),type='model',name=name);mesh1=ET.SubElement(o,'mesh')
 vs=ET.SubElement(mesh1,'vertices');fs=ET.SubElement(mesh1,'triangles')
 for v in m.vertices:ET.SubElement(vs,'vertex',**dict(zip('xyz',map(str,v.tolist()))))
 for tri in m.faces:ET.SubElement(fs,'triangle',**dict(zip(['v1','v2','v3'],map(str,tri.tolist()))))
 ET.SubElement(build,'item',objectid=str(i),transform=f'1 0 0 0 1 0 0 0 1 {x} 128 0')
with ZipFile(out/'Test/Mona N13 snap test.3mf','w',ZIP_DEFLATED) as z:
 z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
