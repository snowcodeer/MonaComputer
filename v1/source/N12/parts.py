import trimesh as t,numpy as np
def load(i):return t.load('source/%02d.stl'%i)
a,b,h,f,l=map(load,[0,1,2,5,6])
z=a.vertices[:,2];a.vertices[:,2]+=4*np.clip((23-z)/15,0,1)
def section(m,i,z):return np.delete(t.intersections.mesh_plane(m,np.eye(3)[i],np.eye(3)[i]*z),i,axis=2)
