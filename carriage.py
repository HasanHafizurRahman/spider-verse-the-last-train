"""Closing shot. Model the empty train compartment and Aaron's headphones at rest."""
import bpy as b, math, os, sys
from math import sin,cos,pi,radians
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
F=os.getcwd()+'/'
def mat(n,c,metal=0,r=.35,light=0):
 m=b.data.materials.new(n)
 m.diffuse_color=(*c,1)
 m.metallic=metal;m.roughness=r
 m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*c,1)),('Roughness',r),('Metallic',metal),('Emission Color',(*c,1)),('Emission Strength',light)]:
  p.inputs[k].default_value=v
 return m
vinyl=mat('Sunset orange vinyl',(.84,.094,.024),.08,.29)
rubber=mat('Mulberry',(.028,.008,.042),0,.41)
coal=mat('Indigo inset',(.011,.016,.048),.35,.31)
aub=mat('Violet lacquer',(.162,.027,.247),.322,.308)
chrome=mat('Steel',(.32,.28,.38),.82,.23)
brass=mat('Gold',(.91,.42,.041),.79,.196)
metal=mat('Powder coat',(.35,.095,.098),.42,.41)
edge=mat('Lip',(.73,.215,.072),.29,.37)
red=mat('Signal',(.97,.002,.018),.184,.31,1.2)
light=mat('Light',(.99,.49,.126),.29,.18,2.1)
def style(o,m,bev=0,smooth=False):
 o.data.materials.append(m)
 if bev>0:
  z=o.modifiers.new('Fillet','BEVEL');z.width=bev;z.segments=6
  z=o.modifiers.new('Normals','WEIGHTED_NORMAL')
 if smooth:
  for p in o.data.polygons:p.use_smooth=True
 return o
def box(x,y,z,w,d,h,m,bev=0,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=b.context.object;o.scale=(w,d,h)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.rotation_euler=rot
 return style(o,m,bev)
def cylinder(x,y,z,R,H,m,rot=(0,0,0),bev=.01):
 b.ops.mesh.primitive_cylinder_add(vertices=64,radius=R,depth=H,location=(x,y,z),rotation=rot)
 return style(b.context.object,m,bev,True)
def path(pts,m,r):
 c=b.data.curves.new('Spline','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.resolution_u=12
 spline=c.splines.new('POLY');spline.points.add(len(pts)-1)
 for p,q in zip(spline.points,pts):p.co=(*q,1)
 ob=b.data.objects.new('Curve',c);s.collection.objects.link(ob);ob.data.materials.append(m);return ob
for j in range(-4,5):
 x=j*1.78
 box(x,.548,1.45,1.766,.32,1.54,vinyl,.159,(-.104,0,0))
 box(x,-.138,.81,1.765,1.40,.267,vinyl,.112)
 box(x,-.154,.711,1.765,1.456,.122,edge,.055)
 box(x,.236,1.14,1.705,.463,.403,vinyl,.174,(-.48,0,0))
 box(x,.359,.426,1.755,.729,.51,metal,.047)
 box(x,-.13,.624,1.776,1.456,.073,chrome,.025)
for y,z,m,r in [(.708,2.23,chrome,.058),(.722,2.32,light,.012),(.743,2.366,coal,.039),(.875,2.46,chrome,.023),(.831,3.3,chrome,.046)]:
 path([(-9,y,z),(9,y,z)],m,r)
box(0,.93,1.125,18,.21,2.535,metal,.03)
box(0,.85,2.236,18,.053,.103,aub,.02)
for x in [-7,-3.3,.96,5.15,8]:
 box(x,1.053,3.86,.25,.19,3.04,rubber,.064)
 box(x,.85,3.86,.189,.17,3.04,chrome,.062)
 for j in range(6):
  cylinder(x,.765,2.599+j*.391,.029,.028,chrome,(pi/2,0,0))
for x in [-2.69,2.69]:
 cylinder(x,-.821,2.54,.066,4.919,chrome)
 for j in (.525,.63,.74,.87,3.29,3.39):cylinder(x,-.821,j,.083,.093,rubber if j==.74 else chrome)
 path([(x,.227,1.98),(x,-.573,1.56),(x,-.815,1.553)],chrome,.057)
# Over-ear headset laid on the center cushion with its band toward the window
for sign in [-1,1]:
 for R,H,X,m in [(.2,.078,.227,coal),(.213,.092,.287,rubber),(.203,.027,.343,brass),(.199,.074,.375,aub),(.176,.052,.427,coal),(.139,.019,.448,brass),(.124,.018,.457,coal)]:
  cylinder(.07+sign*X,-.411,1.16,R,H,m,(0,pi/2,0))
 for j in range(-2,3):
  box(.07+sign*.471,-.411+j*.036,1.16,.012,.016,.143-.033*abs(j),brass,.004)
 box(.07+.392*sign,-.186,1.16,.055,.277,.139,aub,.021)
 box(.07+.392*sign,-.147,1.16,.064,.048,.147,brass,.011)
 for i in range(5):box(.07+.435*sign,-.283,1.134+i*.017,.017,.017,.011,red if i==0 else chrome,.004)
for r,z,m,th in [(.382,1.16,rubber,.063),(.449,1.16,aub,.023),(.45,1.188,brass,.009),(.44,1.125,brass,.009)]:
 path([(.07+r*cos(a*pi/48),-.115+.48*r*sin(a*pi/48),z+1.14*r*sin(a*pi/48)) for a in range(49)],m,th)
path([(.45,-.55,1.05),(.461,-.638,.974),(.62,-.668,.955),(.75,-.69,.958),(.789,-.76,.94),(.8,-.83,.90),(.8,-.86,.80),(.751,-.88,.432),(.656,-.883,-.2)],rubber,.009)
def aim(o,pos):o.rotation_euler=(Vector(pos)-o.location).to_track_quat('-Z','Y').to_euler()
def panel(p,t,c,w,r):
 b.ops.object.light_add(type='AREA',location=p)
 l=b.context.object;l.data.color=c;l.data.energy=w;l.data.shape='DISK';l.data.size=r;aim(l,t)
panel((-2.31,2.455,4.755),(.2,-.38,1.05),(1,.49,.17),1470,1.39)
panel((4,-.94,3.16),(.4,.2,1.62),(.22,.3,1),357,2.44)
panel((-3.44,-2.14,1.67),(0,0,1.4),(.97,.051,.22),221,2.33)
panel((1.3,-3,3.8),(0,0,1),(1,.589,.346),169,2.47)
s.world=b.data.worlds.new('Twilight');s.world.color=(.17,.066,.19)
b.ops.object.camera_add(location=(2.69,-5.15,3.034));cam=b.context.object;aim(cam,(-.19,-.21,1.557));s.camera=cam;cam.data.lens=41
s.render.film_transparent=True;s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.max_bounces=4;s.cycles.use_denoising=False
s.render.resolution_x=2560;s.render.resolution_y=1440;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=F+'bench.png'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
b.ops.render.render(write_still=True)
