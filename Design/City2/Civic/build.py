import bpy,json,math,random,os
from math import sin,cos,pi
from pathlib import Path
out=Path(__file__).parent
random.seed(81)
bpy.ops.wm.read_factory_settings(use_empty=True)
W=(.86,.89,.92,.55); S=(.53,.61,.69,.34); N=(.016,.031,.061,.32); G=(.05,.146,.26,.17)
R=(.95,.018,.005,.38);C=(.012,.49,.82,.29);O=(1,.22,.006,.42)
F=[];V=[];K=[];models={}
def face(q,c):
 F.append(list(range(len(V),len(V)+len(q))));V.extend(q);K.append(c)
def prism(q,z,h,c):
 a=[(x,y,z) for x,y in q];b=[(x,y,z+h) for x,y in q]
 face(b,c);face(a[::-1],c)
 for i in range(len(q)):face([a[i-1],a[i],b[i],b[i-1]],c)
def box(x,y,z,w,d,h,c):
 prism([(x+a*w/2,y+b*d/2) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],z,h,c)
def save(name):
 me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update()
 attr=me.color_attributes.new(name='Civic',type='FLOAT_COLOR',domain='CORNER')
 for p,c in zip(me.polygons,K):
  for j in p.loop_indices:attr.data[j].color=c
 ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob)
 ob.location=(len(models)*66,0,0)
 mat=bpy.data.materials.new(name);mat.use_nodes=True
 nodes=mat.node_tree.nodes;vc=nodes.new('ShaderNodeVertexColor');vc.layer_name='Civic'
 for pin,src in [('Base Color','Color'),('Roughness','Alpha')]:mat.node_tree.links.new(vc.outputs[src],nodes.get('Principled BSDF').inputs[pin])
 me.materials.append(mat)
 models[name]=[([[round(me.vertices[j].co[k]*100,2) for k in range(3)] for j in p.vertices],list(attr.data[p.loop_start].color)) for p in me.polygons]
 V.clear();K.clear();F.clear()
for i in range(6):
 accent=[R,C,O,W,N,C][i];n=[39,51,33,60,44,35][i]
 def ring(j,pad=0):
  a,b=[(18,13),(14,14),(21,13),(14,12),(17,13),(19,14)][i]
  x=0
  if i==1 or i==4:
   t=j*.009 if i==4 else 0
   return [((a+pad)*cos(t+k*pi/12),(b+pad)*sin(t+k*pi/12)) for k in range(24)]
  if i==2:a-=int(j/11)*3
  if i==3:x=3*sin(j*.094)
  a+=pad;b+=pad;v=3 if i!=5 else 7
  return [(x+X,Y) for X,Y in [(-a+v,-b),(a-v,-b),(a,-b+v),(a,b-v),(a-v,b),(-a+v,b),(-a,b-v),(-a,-b+v)]]
 for j in range(n):
  z=j*4;q=ring(j)
  prism(q,z,4.02,random.choice([G,(.068,.17,.29,.19),(.04,.106,.205,.15)]))
  wide=(j%[6,3,1,7,5,4][i]==0)
  prism(ring(j,.72 if wide else .14),z,.82 if wide else .24,W if wide else S)
  if wide:prism(ring(j,.53),z+.82,.13,accent if j%2==0 else N)
  for k,(x,y) in enumerate(q):
   X,Y=q[k-1];d=math.hypot(X-x,Y-y)
   if d<4:continue
   for h in range(round(d/3)):
    t=(h+.5)/round(d/3)
    box(x+t*(X-x),y+t*(Y-y),z+.15,.23,.23,3.85,S)
   if k%4==1 and i!=3:box(x,y,z,1.73,1.78,4.01,W)
   if k%4==2:box(x,y,z,.82,.81,4.01,accent)
 prism(ring(n-1,.88),n*4,1.12,W)
 prism(ring(n-1,.91),n*4+1.12,.24,accent)
 box(0,0,n*4+1.36,12,15,3.2,S)
 for k in range(5):box(0,k*2-4,n*4+4.57,10,1.7,.16,N)
 save(['Meridian','Halo','Cascade','Wave','Helix','Facet'][i])
json.dump(models,open(out/'Civic.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Civic.blend'))

