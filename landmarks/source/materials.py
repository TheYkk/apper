# linear base colours are the fallback; 'tex' is filled from texmap.json once textures are present
import json,os
def c(h): 
    v=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple(round(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92,4) for x in v)
def m(h,rough=.8,metal=0,scale=2,**k): return dict(color=c(h),rough=rough,metal=metal,scale=scale,**k)
MATS=dict(
 limestone=m('cfc4ad',scale=3), limestone_grey=m('b9b4a8',scale=3), marble=m('e9e6df',.4,scale=3), marble_grey=m('b8b9ba',.45,scale=3), marble_red=m('8c4a3c',.45,scale=3),
 travertine=m('d8c394',.7,scale=3), travertine_beige=m('cdbfa3',.7,scale=3), sandstone=m('c9a878',scale=3), sandstone_red=m('b0664a',scale=3), blocks=m('b5a589',scale=4), pyramid=m('c8ad7c',.95,scale=6), rubble=m('a89a84',.95,scale=4), tuff=m('b09478',.95,scale=3), basalt=m('5a5652',.9,scale=3),
 brick=m('9b5a43',.9,scale=2), brick_red=m('8e3b2c',.9,scale=2), rooftile=m('a85a3c',.85,scale=2), concrete=m('b5b3ac',.85,scale=4), concrete_white=m('dedcd5',.8,scale=4),
 plaster_white=m('ece8de',.9,scale=3), plaster_pink=m('cda48f',.9,scale=3), plaster_yellow=m('d9b56e',.9,scale=3), plaster_grey=m('c4c2bb',.9,scale=3),
 lead=m('848a8d',.55,.35,scale=2), copper_green=m('6fa592',.7,.1,scale=2), slate=m('4a4f57',.7,scale=2), tile_turq=m('2f9d95',.3,scale=1), gold=m('d8a63a',.25,1,scale=1), bronze=m('7a5a36',.4,.9,scale=1),
 iron_brown=m('7a5c43',.6,.3,scale=2), paint_red=m('d2432a',.5,.1,scale=2), paint_white=m('ecedea',.5,scale=2), paint_grey=m('8d9296',.5,.2,scale=2), paint_green=m('2f7a4d',.5,scale=2), paint_blue=m('2c5fa8',.5,scale=2), paint_yellow=m('e2b23a',.5,scale=2),
 steel=m('a9b0b5',.3,.9,scale=2), alu=m('c6cbce',.4,.7,scale=2), alu_dark=m('54595e',.45,.7,scale=2),
 glass=m('26343d',.08,.2), glass_blue=m('3f6f8f',.08,.55), glass_dark=m('1b262d',.1,.3), glass_silver=m('5f717c',.14,.65), glass_green=m('3d6b62',.08,.5), glass_bronze=m('5a4632',.1,.5),
 dark=m('15130f',.95), clock=m('f0ebd8',.4,emit=(.25,.23,.17)), wood=m('6b4a2f',.8,scale=2), fabric_white=m('f0f0ec',.7,scale=3,double=True), sail_tile=m('eceade',.35,scale=1.5,double=True),
 paving=m('b3a690',.9,scale=3), paving_grey=m('9a9a96',.9,scale=3), paving_red=m('99604c',.9,scale=3), asphalt=m('45464a',.95,scale=4), grass=m('4f5f3c',1,scale=4), rock=m('8a8073',.95,scale=6), water=m('2a4d58',.05,.1), brick_tan=m('a8704f',.9,scale=2), stone_gold=m('c39f61',.85,scale=3), ashlar_grey=m('b0ada4',.95,scale=4), marble_warm=m('d9ccb2',.5,scale=3), marble_black=m('54565a',.5,scale=3), marble_rose=m('c3a091',.5,scale=3), tile_teal=m('1f7f73',.35,scale=1), flag_red=m('c8102e',.7,double=True), glass_teal=m('2f6472',.08,.5), travertine_grey=m('c4bcab',.9,scale=3), paint_navy=m('24406e',.5,scale=2), stone_cream=m('dccda9',.9,scale=3), stone_tan=m('c9b795',.9,scale=3), stone_ankara=m('a08f78',.9,scale=3), stone_brown=m('a3927a',.9,scale=4), stone_honey=m('c9b088',.9,scale=3), sandstone_pale=m('c4b594',.9,scale=3), stone_grey=m('b5b1a6',.9,scale=4), granite_brown=m('9b7a68',.9,scale=4), plaster_salmon=m('dcae98',.9,scale=3), stone_valens=m('bda47c',.9,scale=3.5), white=m('f4f4f2',.6,double=True),
)
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'texmap.json')
if os.path.exists(_p):
    for k,v in json.load(open(_p)).items(): MATS[k].update(v)
