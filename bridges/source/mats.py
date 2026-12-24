"""Writes one editable Godot ShaderMaterial (.tres) per bridge material, tuned per material kind and bridge."""
import os
c=lambda r,g,b:f'Color({r}, {g}, {b}, 1)'
K=dict(
 paint=dict(edge_width=.022,edge_amount=.55,edge_is_rust=1.,rust_amount=.16,leak_amount=.42,leak_color=c(.30,.20,.13),dirt_amount=.55,dust_on_top=.22,repaint_patches=.14,macro_variation=.11),
 concrete=dict(edge_width=.06,edge_amount=.6,edge_color=c(.74,.72,.67),leak_amount=.62,leak_color=c(.24,.23,.21),dirt_amount=.6,tile_break=1.,macro_variation=.17),
 stone=dict(edge_width=.05,edge_amount=.5,edge_color=c(.74,.69,.60),leak_amount=.72,leak_color=c(.15,.135,.115),dirt_amount=.85,lichen_amount=.30,tile_break=1.,macro_variation=.28,normal_strength=1.25),
 slate=dict(edge_amount=0.,leak_amount=.3,dirt_amount=.5,lichen_amount=.38,macro_variation=.25,dust_on_top=0.),
 ground=dict(edge_amount=0.,leak_amount=0.,dirt_amount=.7,macro_variation=.18,dust_on_top=.12),
 road=dict(edge_amount=0.,leak_amount=0.,dirt_amount=.18,macro_variation=.12,dust_on_top=0.),
 cable=dict(edge_amount=0.,rust_amount=.05,leak_amount=.2,dirt_amount=.3,macro_variation=.1,dust_on_top=0.))
KIND={'paint':'paint','rivet':'paint','concrete':'concrete','granite':'stone','rockface':'stone','portland':'stone','greystone':'stone','slate':'slate','ballast':'ground','asphalt':'ground'}
OV={('forth_bridge','red'):dict(rust_amount=.30),('forth_bridge','red_plain'):dict(rust_amount=.26,repaint_patches=.2),('golden_gate_bridge','orange'):dict(rust_amount=.24,repaint_patches=.20,leak_amount=.5,leak_color=c(.34,.17,.10)),
 ('golden_gate_bridge','orange_plain'):dict(rust_amount=.2),('sydney_harbour_bridge','steel'):dict(rust_amount=.30,leak_amount=.5,leak_color=c(.33,.21,.13)),('millau_viaduct','white'):dict(rust_amount=0.,edge_is_rust=0.,edge_amount=0.,leak_amount=.32,leak_color=c(.33,.33,.31)),
 ('canakkale_1915_bridge','tower_red'):dict(rust_amount=.05,edge_amount=.2,leak_amount=.4,leak_color=c(.22,.06,.05),repaint_patches=.08),('canakkale_1915_bridge','tower_white'):dict(rust_amount=.06,edge_amount=.2),('canakkale_1915_bridge','deck_paint'):dict(rust_amount=.06,edge_amount=.2),
 ('15_july_martyrs_bridge','steel'):dict(rust_amount=.18,leak_amount=.55,repaint_patches=.18),('yavuz_sultan_selim_bridge','steel'):dict(rust_amount=.05,edge_amount=.2),('malabadi_bridge','stone'):dict(lichen_amount=.45,leak_amount=.8),('varda_viaduct','stone'):dict(lichen_amount=.26,leak_amount=.85),
 ('tower_bridge','granite'):dict(lichen_amount=.10,dirt_amount=.6,leak_amount=.5,leak_color=c(.12,.115,.105)),('tower_bridge','portland'):dict(lichen_amount=.08,dirt_amount=.6,leak_amount=.5,leak_color=c(.14,.13,.115)),('tower_bridge','gold'):dict(rust_amount=0.,edge_amount=0.,leak_amount=.3)}
for m in('timber','rail_steel'): OV['*',m]=dict(rust_amount=.0 if m=='timber' else .42,edge_amount=0.,dirt_amount=.8)
def write(b,d):
    os.makedirs(d,exist_ok=True)
    for n,m in b.mats.items():
        t=m['tex']
        if not t or not any(k[1]==n for k in b.d): continue
        k='cable' if n in('cable','stay','galv') else 'road' if t.startswith('road_') else KIND[t]; p=dict(K[k]); p.update(OV.get(('*',n),{})); p.update(OV.get((b.name,n),{}))
        if b.tide and k in('stone','concrete','paint') : p['tide_top']=float(b.tide[1]-1.2)
        lin=m['color']; s=[(x*12.92 if x<=.0031308 else 1.055*x**(1/2.4)-.055) for x in lin]; p['tint']=c(*[round(float(x),4) for x in s])
        T=[('albedo_tex',t+'_alb.jpg'),('normal_tex',t+'_nrm.jpg'),('orm_tex',t+'_orm.jpg'),('grunge_tex','grunge.png'),('rust_tex','rust_alb.jpg')]
        o='[gd_resource type="ShaderMaterial" load_steps=7 format=3]\n\n[ext_resource type="Shader" path="res://bridges/shaders/bridge_layers.gdshader" id="1"]\n'+''.join(f'[ext_resource type="Texture2D" path="res://bridges/textures/{f}" id="{i+2}"]\n' for i,(_,f) in enumerate(T))
        o+=f'\n[resource]\nresource_name = "{n}"\nshader = ExtResource("1")\n'+''.join(f'shader_parameter/{u} = ExtResource("{i+2}")\n' for i,(u,_) in enumerate(T))+''.join(f'shader_parameter/{u} = {v}\n' for u,v in p.items())
        open(f'{d}/{n}.tres','w').write(o)
