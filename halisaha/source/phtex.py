"""Bring Poly Haven scans into the material set (colour balanced so the tints and the painter control the hue)."""
import numpy as np, os; from PIL import Image
P=os.path.expanduser('~/ph/t/'); T=os.path.expanduser('~/halisaha/tex/')
def c(n): return np.asarray(Image.open(P+n+'_c.jpg').convert('RGB'),np.float32)/255
def out(name,a,src,rough=1.,nk=1.):
    f=lambda x:Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)); f(a).save(T+name+'_c.jpg',quality=93)
    n=np.asarray(Image.open(P+src+'_n.jpg').convert('RGB'),np.float32)/255; f((n-.5)*nk+.5).save(T+name+'_n.jpg',quality=92); r=np.asarray(Image.open(P+src+'_r.jpg').convert('RGB'),np.float32)/255; r[...,1]*=rough; r[...,2]=0; f(r).save(T+name+'_r.jpg',quality=90)
def neutral(a,mean,k=1.,sat=0.):
    l=a.mean(-1,keepdims=True); g=l+(a-l)*sat; m=g.mean((0,1)); return (g/m-1)*k*mean+mean if sat==0 else np.clip((g-m)*k+np.asarray(mean),0,1)
out('concrete',neutral(c('concrete_floor_worn_001'),.62,1.3)*np.array((1.01,1,.965)),'concrete_floor_worn_001',1.05)
out('concwall',neutral(c('concrete_wall_008'),.60,1.5)*np.array((1.01,1,.96)),'concrete_wall_008')
a=neutral(c('asphalt_04'),.33,1.5)*np.array((1,1,1.03)); out('asphalt',a,'asphalt_04')
out('paving',neutral(c('concrete_pavers_02'),(.53,.50,.46),1.15,.6),'concrete_pavers_02')
out('brick',np.clip(c('red_brick_03')*1.12,0,1),'red_brick_03'); out('stone',neutral(c('stone_wall_04'),(.50,.48,.44),1.05,.9),'stone_wall_04')
out('wood',neutral(c('wood_floor_deck'),(.50,.34,.22),.8,.6),'wood_floor_deck',1.1); out('rooftile',neutral(c('clay_roof_tiles_02'),(.62,.33,.22),.85,.8),'clay_roof_tiles_02')
out('grass',neutral(c('grass_ground'),(.27,.34,.13),1.2,.9),'grass_ground')
out('plaster',np.repeat(neutral(c('painted_plaster_wall'),.86,1.),1,2)[...,:3],'painted_plaster_wall'); out('rubber',neutral(c('rubberized_track'),.84,1.)[...,:3],'rubberized_track')
out('bark',c('bark_brown_02')*.9,'bark_brown_02'); out('rust',c('rusty_metal_04'),'rusty_metal_04')
