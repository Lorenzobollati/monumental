"""Ajustes PBR sobre material base. Imágenes CC0 de Poly Haven, empaquetadas."""
def packed(k):
 im=b.data.images.load(str(root/'assets'/k),check_existing=True)
 im.pack();im.filepath='//../assets/'+k
 return im
def skin(m,asset,span,gain,ratio=.8,bump=.06,object_space=False):
 n=m.node_tree.nodes;l=m.node_tree.links.new
 p=n['Principled BSDF']
 vec=n.new('ShaderNodeVectorMath');vec.operation='SCALE';vec.inputs['Scale'].default_value=1/span
 l(n.new('ShaderNodeTexCoord').outputs['Object'] if object_space else n.new('ShaderNodeNewGeometry').outputs['Position'],vec.inputs[0])
 coord=vec.outputs[0]
 if asset in ['dirt_aerial_02','aerial_grass_rock','grass_ground']:
  jitter=n.new('ShaderNodeTexNoise');jitter.inputs['Scale'].default_value=.59;jitter.inputs['Detail'].default_value=2
  l(coord,jitter.inputs[0])
  blend=n.new('ShaderNodeVectorMath');blend.operation='MULTIPLY_ADD'
  l(jitter.outputs[1],blend.inputs[0]);blend.inputs[1].default_value=(1.26,1.26,1.26);l(coord,blend.inputs[2])
  coord=blend.outputs[0]
 def tex(ch):
  x=n.new('ShaderNodeTexImage');x.image=packed(asset+'_'+ch+'.jpg')
  if ch=='Displacement':x.image.colorspace_settings.name='Non-Color'
  x.projection='BOX';x.projection_blend=.21;l(coord,x.inputs[0]);return x.outputs[0]
 a=n.new('ShaderNodeMixRGB');a.blend_type='MULTIPLY';a.inputs[0].default_value=1
 a.inputs[2].default_value=tuple(gain)+(1,);l(tex('Diffuse'),a.inputs[1])
 z=n.new('ShaderNodeMixRGB');z.inputs[0].default_value=ratio
 if p.inputs[0].is_linked:l(p.inputs[0].links[0].from_socket,z.inputs[1])
 else:z.inputs[1].default_value=m.diffuse_color
 l(a.outputs[0],z.inputs[2]);l(z.outputs[0],p.inputs[0])
 bn=n.new('ShaderNodeBump');bn.inputs['Strength'].default_value=.52;bn.inputs['Distance'].default_value=bump
 l(tex('Displacement'),bn.inputs['Height']);l(bn.outputs['Normal'],p.inputs['Normal'])
 return m
skin(con,'concrete_wall_004',7.6,(2.15,2.24,2.5),.75,.083)
skin(stone,'brushed_concrete',3.1,(2.25,2.25,2.35),.75,.067)
skin(earth,'excavated_soil_wall',4,(1.2,1.4,1.52),.94,.14)
skin(wet,'dirt_aerial_02',9,(.87,.8,.73),.92,.27)
skin(pave,'concrete_pavement',5,(1.22,1.26,1.29),.86,.08)
skin(road,'aerial_asphalt_01',14,(.92,.91,.83),.98,.08)
skin(sand,'aerial_sand',6,(1.58,1.5,1.21),.87,.074)
skin(gravel,'gravel',1.8,(3.45,4.8,5.55),.87,.14)
skin(park,'aerial_grass_rock',65,(1.15,1.49,1.9),.85,.44)
skin(grass,'grass_ground',6,(.31,1.55,.47),.68,.029)
skin(lime,'grass_ground',7,(.43,1.86,.6),.65,.035)
fill=skin(mat('Suelo removido','8c5333',4),'farm_soil',1.8,(1.1,1.05,1.03),.96,.14,True)
soil=skin(mat('Ruedas sobre barro','533529',3),'aerial_mud_1',11,(2.1,1.58,1.24),.86,.12)
ballast=skin(mat('Relleno de obra','805a37',2),'dirt_aerial_02',13,(1.2,1.07,.95),.92,.22)
form=skin(mat('Tablón','a27543',4),'brushed_concrete',2,(1.25,.8,.48),.66,.06)
night=mat('Ventana cálida','ffd195',0,0,0)
def after_dark(m,level):
 p=m.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=m.diffuse_color
 for t,v in [(0,0),(143,0),(147,level)]:key(p.inputs['Emission Strength'],'default_value',t,v)
after_dark(night,2.4)
after_dark(red,.05)
rubber=mat('Caucho','242329',12)
alloy=mat('Cromo','c6c3b8',0,.81)
paint=mat('Marfil industrial','e0e0d6',0,.24)
bodywork=mat('Acero pintado','ab4028',0,.26)
iron=mat('Hierro mate','424144',1,.41)
mirror=mat('Vidrio de cabina','354958',0,.57)
mirror.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.125
glass.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.2
gold.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.32
skin(gold,'brushed_concrete',1.2,(4,1.9,.23),.25,.011,True)
lamp=mat('Faro','fff3ce',0,.2,1.5)


for item,mul in [(paint,(2,2,1.92)),(bodywork,(1.7,.45,.23)),(iron,(.24,.23,.22)),(rubber,(.17,.14,.12))]:
 skin(item,'brushed_concrete',.91,mul,.32,.009,True)
for item in (bodywork,paint,gold,rubber,iron):
 n=item.node_tree.nodes;l=item.node_tree.links.new
 base=n['Principled BSDF'].inputs['Base Color']
 dust=n.new('ShaderNodeTexNoise');dust.inputs['Scale'].default_value=4.5;dust.inputs['Detail'].default_value=6
 l(n.new('ShaderNodeTexCoord').outputs['Object'],dust.inputs[0])
 ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.54;ramp.color_ramp.elements[1].position=.77
 l(dust.outputs[0],ramp.inputs[0])
 mix=n.new('ShaderNodeMixRGB');l(ramp.outputs[0],mix.inputs[0]);l(base.links[0].from_socket,mix.inputs[1]);mix.inputs[2].default_value=(.12,.072,.043,1);l(mix.outputs[0],base)
