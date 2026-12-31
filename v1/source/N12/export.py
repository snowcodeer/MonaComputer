from trim import *
import base64
models={}
def enc(a):return base64.b64encode(a.tobytes()).decode()
def save(name,o,part=None):
 m=mesh(o)
 models[name]=[enc(np.round(m.vertices*100).astype('<i2')),enc(m.faces.astype('<u4'))]
 if part:
  p=Path('CAD')/(part+'.stl')
  m.export(p)
  m1=t.load(p);assert m1.is_volume and m1.body_count==1
  print(p,m1.extents.round(2))
Path('CAD').mkdir(exist_ok=True)
for name,o,part in [('0',A,'01 Base'),('1',B,'02 Keyboard deck and neck'),('5',front(orange),None),('rim',front(white),None),('bolt',S,None),('nut',I,None)]:save(name,o,part)
save("2",H)
save("housingPrint",shell.rotate((180,0,0)).translate((0,0,9.3)),"04 Matching side-port housing")
# y=-32 centre section, cut away the near side of the socket
section=box(43,-37,1,24,10,24)
for name,part in [('ledge',shell),('glass',head(L)),('clipcolor',orange)]:
 save(name,front(max((part^section).decompose(),key=lambda m:m.volume())))
for j in range(9):
 part=(frame(.52*j/8)-orange)^section
 save('snap'+str(j),front(max(part.decompose(),key=lambda m:m.volume())))
P=Path('Test pair');P.mkdir(exist_ok=True)
for name,part in [('Clip',F),('Socket',shell)]:
 crop=box(45,-32,.5,16,14,20)
 m=mesh(max((part^crop).decompose(),key=lambda m:m.volume()).rotate((180,0,0)).translate((-45,-32,9.3)))
 m.export(P/(name+'.stl'));print(name,m.extents)

for name,o in [('03 Flush bezel',F),('White',white),('Accent',orange)]:
 save('print'+name,o.rotate((180,0,0)).translate((0,0,9.3)),name if name.startswith('03') else None)
 if name in ['White','Accent']:
  Path('Dual').mkdir(exist_ok=True);mesh(o.rotate((180,0,0)).translate((0,0,9.3))).export('Dual/'+name+'.stl')
for pos,x in [('front',27),('rear',0)]:
 for i,o in enumerate([A,B,S,I][:2 if pos=='front' else 4]):
  m=o^box(x-65,55,45,130,170,120)
  save(pos+str(i),max(m.decompose(),key=lambda obj:obj.volume()))
cutaway=H^box(-60,103,44,120,39,24)
save('roof',max(cutaway.decompose(),key=lambda g:g.volume()))
Path('n12.json').write_text(json.dumps(models))
