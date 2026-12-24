"""Position of each model origin and heading of its front, from OpenStreetMap outlines (via Nominatim)."""
import json,math
src=open('osmget.py').read(); exec(src[src.index('def rect'):src.index('for n,q in Q.items')])
def poly(e):
    q=e['geojson']; return q['coordinates'][0] if q['type']=='Polygon' else max(q['coordinates'],key=lambda c:len(c[0]))[0]
def osm(f,i=0): 
    e=json.load(open(f'osm/{f}.json')); e=e if isinstance(e,dict) else e[i]; L,S,az,la,lo=rect(poly(e)); return la,lo,az
# name: (lat, lon) of an anchor point, model coordinates (x, z) of that point, heading of the front, confidence of heading
A={}
def P(n,ll,F,x=0,z=0,h='outline',note=None): A[n]=(ll[0],ll[1],x,z,F%360,h,note)
g=lambda n,i=0:osm(n,i)
P('atakule',g('atakule'),180)
P('anitkabir',g('r_anit_moz2'),232.4,0,-96.1)
P('kocatepe_mosque',g('kocatepe_mosque'),339.5,0,14.6)
P('tbmm',(39.911802,32.851076),13.1,h='outline and photo')
P('presidential_complex',g('r_cb'),66.3)
P('hagia_sophia',(41.008514,28.97999),303.9)
P('blue_mosque',g('blue_mosque'),313.6,0,20); P('suleymaniye_mosque',g('suleymaniye_mosque'),317.6,0,18.2); P('camlica_mosque',g('camlica_mosque'),331.6,0,16.7)
P('ortakoy_mosque',g('ortakoy_mosque'),321.3,0,.8); P('galata_tower',g('galata_tower'),0,h='round')
P('maidens_tower',g('maidens_tower'),260.9,h='axis from outline, side assumed'); P('dolmabahce_palace',(41.03909,29.000551),158.4)
P('camlica_tower',g('camlica_tower'),0,h='round'); P('istanbul_sapphire',g('istanbul_sapphire'),177.4,8,4)
P('haydarpasa_station',(40.996279,29.018828),233.7,0,-9.2); P('rumeli_fortress',g('rumeli_fortress'),95.2,14.8,2.6); P('valens_aqueduct',g('valens_aqueduct'),214.9,h='outline (same from both sides)')
P('istanbul_airport_tower',(41.284057,28.71763),84.7,h='axis from outline, side assumed')
P('selimiye_mosque',g('selimiye_mosque'),320,0,12); P('bursa_ulu_cami',g('bursa_ulu_cami'),353.6,0,2.6); P('canakkale_martyrs_memorial',g('canakkale_martyrs_memorial',1),66.4,h='four-way symmetric')
P('library_of_celsus',g('library_of_celsus'),104.2,0,-4.2); P('izmir_clock_tower',g('izmir_clock_tower'),25.3,h='outline (same from all sides)'); P('aspendos_theatre',g('aspendos_theatre'),90.9,0,-17)
P('hadrians_gate',g('hadrians_gate'),48.2,0,-.5); P('alanya_red_tower',g('alanya_red_tower'),59,h='outline (octagon)'); P('mevlana_museum',g('mevlana_museum',1),268.3,0,-16)
P('cifte_minareli_medrese',g('cifte_minareli_medrese'),348.6); P('ishak_pasha_palace',g('ishak_pasha_palace'),205.1,1.6,1)
P('eiffel_tower',g('eiffel_tower'),44.1); P('arc_de_triomphe',g('arc_de_triomphe'),115.2); P('elizabeth_tower_big_ben',g('elizabeth_tower_big_ben'),6.3)
P('colosseum',g('colosseum',1),None or 0); P('leaning_tower_of_pisa',g('leaning_tower_of_pisa'),270,h='set so the tower leans south')
P('brandenburg_gate',g('brandenburg_gate'),83.4); P('parthenon',g('parthenon'),77.1); P('saint_basils_cathedral',g('saint_basils_cathedral'),328.2,0,2.5,h='outline and photo'); P('berlin_tv_tower',g('berlin_tv_tower'),0,h='round')
P('pyramids_of_giza',g('pyramids_of_giza'),179.8); 
bk=json.load(open('osm/burj_khalifa.json'))[0]; P('burj_khalifa',(25.19723,55.27414),187)
r=poly(json.load(open('osm/burj_al_arab.json'))[0]); ap=max(r,key=lambda p:p[1]-p[0]); P('burj_al_arab',(ap[1],ap[0]),128.5,0,-40)
P('taj_mahal',g('taj_mahal'),179.6); P('petronas_towers',g('petronas_towers'),319.9); P('taipei_101',(25.03366,121.56486),1.2); P('marina_bay_sands',(1.28369,103.860661),116.1)
P('sydney_opera_house',g('sydney_opera_house'),193.3,0,-.5); P('empire_state_building',g('empire_state_building'),28.9,0,.5); P('us_capitol',g('us_capitol'),90,0,4.4)
P('space_needle',g('space_needle'),0,h='assumed'); P('cn_tower',g('cn_tower'),106.4); P('tokyo_tower',g('tokyo_tower'),34.2); P('chichen_itza',g('chichen_itza'),24.1); P('gateway_arch',g('gateway_arch',1),107.6)
# Colosseum: long axis from second moments of the ellipse part of the outline
r=poly(json.load(open('osm/colosseum.json'))[1]); la0,lo0=A['colosseum'][:2]; k=math.cos(math.radians(la0))*111320
best=max(range(180),key=lambda a:min(max(s*((p[0]-lo0)*k*math.sin(math.radians(a))+(p[1]-la0)*110574*math.cos(math.radians(a))) for p in r) for s in(-1,1)))
print('colosseum long axis',best)
A['colosseum']=(41.89021,12.49223,0,0,(best+90)%360,'outline',None)
O={}
for n,(la,lo,x,z,F,h,note) in A.items():
    f=math.radians(F); E=z*math.sin(f)+x*math.sin(f-math.pi/2); N=z*math.cos(f)+x*math.cos(f-math.pi/2)
    O[n]=dict(lat=round(la-N/110574,6),lon=round(lo-E/(111320*math.cos(math.radians(la))),6),heading=round(F,1),godot_rotation_y=round((180-F)%360,1),heading_source=h,**({'note':note} if note else {}))
json.dump(O,open('place.json','w'),indent=1); L=json.load(open('loc.json')); assert set(O)==set(L)
for n in L:
    d=math.hypot((O[n]['lat']-L[n][0])*110574,(O[n]['lon']-L[n][1])*111320*math.cos(math.radians(L[n][0])))
    print(n,O[n]['lat'],O[n]['lon'],O[n]['heading'],'moved',round(d),'m')
